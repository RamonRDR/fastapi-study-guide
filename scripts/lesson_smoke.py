"""Fixed lesson examples from M01 on, run as published.

Requires the hashed lock in requirements/runtime.txt. Each module keeps its
cases in inventory-service/steps/mNN/cases.json: lesson slug -> list of groups.
A group has a server command with its ordered curl requests and expected
responses, migration or pytest commands with their expected output, or both.
The time and the alignment that pytest prints are not compared. Every
server starts on 127.0.0.1 with an ephemeral port, once per client, so that
in-memory state is always the same. Databases are SQLite files in a temporary
folder that is deleted after each group. Access tokens change on every login:
the word TOKEN in a request stands for the last one received, and the fixed
responses show TOKEN in its place. Lesson Markdown is never executed.

    python -m scripts.lesson_smoke [m01 ...]
"""
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from scripts.m00_smoke import BASE, ROOT, TIMEOUT, Server, curl_path

STEPS = "inventory-service/steps"
MODULE = re.compile(r"m(?:0[1-9]|1[0-2])")
METHODS = ("GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS")
ACCESS_TOKEN = re.compile(r'("access_token":")([^"]+)(")')
CASE_KEYS = {"curl", "status", "type", "headers", "body"}
WORKERS = 4


def modules(root=ROOT):
    return sorted(p.parent.name for p in (root / STEPS).glob("m*/cases.json") if MODULE.fullmatch(p.parent.name))


def load_cases(module, root=ROOT):
    if not MODULE.fullmatch(module):
        raise ValueError("unknown module: " + module)
    cases = json.loads((root / STEPS / module / "cases.json").read_text(encoding="utf-8"))
    for slug, groups in cases.items():
        for group in groups:
            if set(group) - {"server", "requests", "commands"} or not any(group.values()) or \
                    bool(group.get("server")) != bool(group.get("requests")):
                raise ValueError(slug + ": a group needs commands or a server with requests")
            for step in group.get("commands", []):
                if set(step) != {"run", "output"}:
                    raise ValueError(slug + ": unexpected command fields")
                check_command(module, step["run"])
            if "server" in group:
                check_server(module, group["server"])
            for case in group.get("requests", []):
                if set(case) - CASE_KEYS or not {"curl", "status", "type", "body"} <= set(case):
                    raise ValueError(slug + ": unexpected case fields")
                parse_curl(case["curl"], module, root)
    return cases


def check_server(module, command):
    folder = re.escape(STEPS + "/" + module)
    if not re.fullmatch(r"python -m uvicorn [a-z_][a-z0-9_.]*:app --app-dir " + folder +
                        r"/(?:examples|start|solution) --host 127\.0\.0\.1 --port 8000", command):
        raise ValueError("unsupported server command: " + command)


def check_migration(module, command):
    folder = re.escape(STEPS + "/" + module)
    if not re.fullmatch(r"python -m alembic -c " + folder + r"/(?:examples|solution)/migrations/alembic\.ini "
                        r"(?:(?:upgrade|downgrade) (?:head|base|-1|[0-9]{4})|current|history|check)", command):
        raise ValueError("unsupported migration command: " + command)


def check_tests(module, command):
    folder = re.escape(STEPS + "/" + module)
    if not re.fullmatch(r"python -m pytest -q " + folder + r"/(?:examples/test_[a-z_]+\.py|start|solution)", command):
        raise ValueError("unsupported test command: " + command)


def check_command(module, command):
    (check_tests if " pytest " in command else check_migration)(module, command)


def request_file(argument, module, command, root):
    """Bodies live in files, so that the same command works in every shell."""
    if not re.fullmatch("@" + re.escape(STEPS + "/" + module) + r"/requests/[a-z0-9-]+\.(?:json|txt)", argument):
        raise ValueError("request data must come from the requests folder: " + command)
    return root / argument[1:]


def parse_curl(command, module, root=ROOT):
    """Map a published curl command to (method, path, headers, data); reject anything else."""
    words = shlex.split(command)
    if not words or words[0] not in ("curl", "curl.exe"):
        raise ValueError("unsupported command: " + command)
    method, url, headers, data = None, None, [], None
    rest = iter(words[1:])
    for word in rest:
        if word == "-i":
            continue
        if word == "-I":
            method = "HEAD"
        elif word == "-X":
            method = next(rest, None)
        elif word == "-H":
            text = next(rest, "")
            # Values with double quotes, such as an ETag, also live in files.
            if text.startswith("@"):
                text = request_file(text, module, command, root).read_text(encoding="utf-8").rstrip("\n")
            name, separator, value = text.partition(": ")
            if not separator or "\n" in value:
                raise ValueError("invalid header in: " + command)
            headers.append((name, value))
        elif word == "-b":
            headers.append(("Cookie", next(rest, "")))
        elif word == "-d":
            # curl -d drops line breaks when it reads a file.
            source = request_file(next(rest, ""), module, command, root)
            data = source.read_bytes().replace(b"\r", b"").replace(b"\n", b"")
        elif url is None and word.startswith(BASE + "/"):
            url = word[len(BASE):]
        else:
            raise ValueError("unsupported curl option in: " + command)
    method = method or ("GET" if data is None else "POST")
    if url is None or method not in METHODS:
        raise ValueError("unsupported command: " + command)
    if data is not None and not any(name.lower() == "content-type" for name, _ in headers):
        raise ValueError("a request body needs a Content-Type: " + command)
    return method, url, headers, data


def response(status, headers, body):
    lowered = {name.lower(): value for name, value in headers}
    return status, lowered.get("content-type", "").split(";")[0].strip(), lowered, body.decode("utf-8")


def urllib_call(url, method, path, headers, data):
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    request = urllib.request.Request(url + path, data=data, method=method)
    for name, value in headers:
        request.add_header(name, value)
    try:
        answer = opener.open(request, timeout=TIMEOUT)
    except urllib.error.HTTPError as error:
        answer = error
    with answer:
        return response(answer.status, answer.headers.items(), answer.read())


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def curl_call(url, method, path, headers, data):
    command = [curl_path(), "-sS", "-i", "--noproxy", "*", "--max-time", str(int(TIMEOUT))]
    command += ["-I"] if method == "HEAD" else ["-X", method]
    for name, value in headers:
        command += ["-H", name + ": " + value]
    if data is not None:
        command += ["--data-binary", "@-"]
    output = subprocess.run(command + [url + path], input=data, capture_output=True,
                            timeout=TIMEOUT + 5, check=True).stdout
    head, _, body = output.partition(b"\r\n\r\n")
    lines = head.decode("latin-1").split("\r\n")
    return response(int(lines[0].split()[1]), [tuple(line.split(": ", 1)) for line in lines[1:]], body)


def exchange(url, command, module, call, token):
    """Send one published request; return its response, without the real token, and the token to use next."""
    method, path, headers, data = parse_curl(command, module)
    if ("Authorization", "Bearer TOKEN") in headers:
        if token is None:
            raise ValueError("no token was received before: " + command)
        headers = [(name, value.replace("TOKEN", token) if name == "Authorization" else value) for name, value in headers]
    status, media_type, answered, body = call(url, method, path, headers, data)
    found = ACCESS_TOKEN.search(body)
    if found:
        token = found[2]
        body = ACCESS_TOKEN.sub(r"\1TOKEN\3", body)
    return (status, media_type, answered, body), token


def compare(label, case, actual):
    status, media_type, headers, body = actual
    errors = []
    if status != case["status"]:
        errors.append("%s: expected status %d, got %d" % (label, case["status"], status))
    if media_type != case["type"]:
        errors.append("%s: expected media type %r, got %r" % (label, case["type"], media_type))
    for name, value in case.get("headers", {}).items():
        if headers.get(name) != value:
            errors.append("%s: expected header %s: %s, got %r" % (label, name, value, headers.get(name)))
    if case["body"] is not None and body != case["body"]:
        errors.append("%s: unexpected body %r" % (label, body))
    return errors


def database_environment(folder):
    url = "sqlite:///" + (Path(folder) / "lesson.db").as_posix()
    return {"PRACTICE_DATABASE_URL": url, "INVENTORY_DATABASE_URL": url}


def run_command(command, extra):
    """Return the combined output of a fixed command, without the time and the alignment of pytest."""
    environment = dict(os.environ, PYTHONUNBUFFERED="1", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
                       PYTEST_ADDOPTS="-p no:cacheprovider", **extra)
    result = subprocess.run([sys.executable] + shlex.split(command)[1:], cwd=ROOT, env=environment, text=True,
                            encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=TIMEOUT * 3)
    output = "\n".join(line.rstrip() for line in result.stdout.strip().splitlines())
    if " pytest " in command:
        output = re.sub(r" in [0-9.]+s$", "", re.sub(r"(?m) +(\[ *[0-9]+%\])$", r" \1", output))
    return output + ("\nexit code %d" % result.returncode if result.returncode else "")


def run_group(module, slug, group, client, call):
    errors = []
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        extra = database_environment(folder)
        for step in group.get("commands", []):
            output = run_command(step["run"], extra)
            if output != step["output"]:
                errors.append("%s/%s %s: unexpected output %r" % (module, slug, step["run"], output))
        if "server" in group:
            token = None
            with Server(group["server"], extra) as server:
                for case in group["requests"]:
                    label = "%s/%s %s %s" % (module, slug, client, case["curl"])
                    actual, token = exchange(server.url, case["curl"], module, call, token)
                    errors.extend(compare(label, case, actual))
    return len(group.get("commands", [])) + len(group.get("requests", [])), errors


def run(selected=None, require_curl=None):
    if require_curl is None:
        require_curl = os.environ.get("LESSON_SMOKE_REQUIRE_CURL") == "1"
    clients = [("urllib", urllib_call)]
    if curl_path():
        clients.append(("curl", curl_call))
    elif require_curl:
        return 0, ["curl not found but required"]
    else:
        print("curl: unverified (not found)")
    jobs = [(module, slug, group, name, call) for module in (selected or modules())
            for slug, groups in load_cases(module).items() for group in groups
            for name, call in (clients if "server" in group else clients[:1])]
    if not jobs:
        return 0, ["no lesson cases found"]
    checks, errors = 0, []
    with ThreadPoolExecutor(WORKERS) as pool:
        for count, found in pool.map(lambda job: run_group(*job), jobs):
            checks += count
            errors.extend(found)
    return checks, errors


if __name__ == "__main__":
    total, problems = run(sys.argv[1:])
    for problem in problems:
        print(problem, file=sys.stderr)
    print("Lesson examples: %d checks; %d errors." % (total, len(problems)))
    raise SystemExit(bool(problems))
