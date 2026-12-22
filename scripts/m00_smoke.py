"""Fixed M00 examples, run as published. Not a compatibility certification.

Requires the hashed lock in requirements/runtime.txt. Starts each server
command published in M00 on 127.0.0.1 with an ephemeral port, sends the
published requests with urllib and curl, and compares status, media type and
exact body text. Lesson Markdown is never executed; only the cases below are.
"""
import os
import re
import shlex
import shutil
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STEPS = "inventory-service/steps/m00"
BASE = "http://127.0.0.1:8000"
TIMEOUT = 20.0
READY = re.compile(r"Uvicorn running on http://127\.0\.0\.1:([0-9]+) \(Press CTRL\+C to quit\)")
JSON, PROBLEM = "application/json", "application/problem+json"
TEXT, HTML = "text/plain", "text/html"

SOLUTION = "python -m uvicorn main:app --app-dir " + STEPS + "/solution --host 127.0.0.1 --port 8000"
START = "python -m uvicorn main:app --app-dir " + STEPS + "/start --host 127.0.0.1 --port 8000"
ASGI = "python -m uvicorn asgi_hello:app --app-dir " + STEPS + "/solution --host 127.0.0.1 --port 8000"
BUGGY = "python -m uvicorn buggy:app --app-dir " + STEPS + "/solution --host 127.0.0.1 --port 8000"
SERVICE = "python inventory-service/app/main.py --port 8000"

HEALTH = '{"status":"ok"}'
NOT_FOUND = '{"detail":"Not Found"}'
SERVICE_HEALTH = '{"status":"ok","serviceVersion":"0.1.0"}'
PRODUCT = ('{"id":1,"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables",'
           '"priceCents":1290,"quantity":120}')
NO_SKU = '{"type":"about:blank","title":"Not Found","status":404,"detail":"No product has this SKU."}'

# lesson slug -> ((server command, ((curl command, status, media type, body), ...)), ...)
# A None body means that only status and media type are compared.
CASES = {
    "asgi-and-uvicorn": ((ASGI, (("curl -i http://127.0.0.1:8000/", 200, TEXT, "Hello from ASGI"),)),),
    "first-application": (
        (START, (("curl -i http://127.0.0.1:8000/health", 404, JSON, NOT_FOUND),)),
        (SOLUTION, (("curl -i http://127.0.0.1:8000/health", 200, JSON, HEALTH),)),
    ),
    "interactive-docs": ((SOLUTION, (
        ("curl -I http://127.0.0.1:8000/docs", 200, HTML, None),
        ("curl -I http://127.0.0.1:8000/redoc", 200, HTML, None),
        ("curl http://127.0.0.1:8000/openapi.json", 200, JSON, None),
    )), (START, (("curl -I http://127.0.0.1:8000/docs", 200, HTML, None),))),
    "project-layout": ((SERVICE, (("curl http://127.0.0.1:8000/health", 200, JSON, SERVICE_HEALTH),)),),
    "reload-and-debugging": ((BUGGY, (
        ("curl -i http://127.0.0.1:8000/price", 500, TEXT, "Internal Server Error"),)),),
    "calling-your-api": ((SERVICE, (
        ("curl http://127.0.0.1:8000/health", 200, JSON, SERVICE_HEALTH),
        ("curl -i http://127.0.0.1:8000/products/CBL-001", 200, JSON, PRODUCT),
        ("curl -i http://127.0.0.1:8000/products/ZZZ-999", 404, PROBLEM, NO_SKU),
    )),),
}
CLIENT_OUTPUT = """200 application/json
{'id': 1, 'sku': 'CBL-001', 'name': 'USB-C cable 1 m', 'category': 'cables', 'priceCents': 1290, 'quantity': 120}
404 application/problem+json
{'type': 'about:blank', 'title': 'Not Found', 'status': 404, 'detail': 'No product has this SKU.'}"""
FLAGS = {"-i": "GET", "-I": "HEAD"}


def parse_curl(command):
    """Map a published curl command to (method, path); reject anything else."""
    words = shlex.split(command)
    if not words or words[0] not in ("curl", "curl.exe") or not words[-1].startswith(BASE + "/"):
        raise ValueError("unsupported M00 command: " + command)
    method = "GET"
    for flag in words[1:-1]:
        if flag not in FLAGS:
            raise ValueError("unsupported curl option: " + flag)
        method = FLAGS[flag]
    return method, words[-1][len(BASE):]


def server_arguments(command):
    """Run a published server command with this interpreter and a free port."""
    words = shlex.split(command)
    if words[0] != "python" or words[-2:] != ["--port", "8000"]:
        raise ValueError("unsupported server command: " + command)
    return [sys.executable] + words[1:-1] + ["0"]


class Server:
    def __init__(self, command, extra=None):
        self.command = command
        self.extra = extra or {}
        self.lines = []

    def _collect(self, stream):
        for line in stream:
            self.lines.append(line.rstrip("\r\n"))

    def __enter__(self):
        environment = dict(os.environ, PYTHONUNBUFFERED="1", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", **self.extra)
        self.process = subprocess.Popen(server_arguments(self.command), cwd=ROOT, env=environment,
                                        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                        text=True, encoding="utf-8")
        self.readers = [threading.Thread(target=self._collect, args=(s,), daemon=True)
                        for s in (self.process.stdout, self.process.stderr)]
        for reader in self.readers:
            reader.start()
        deadline = time.monotonic() + TIMEOUT
        while time.monotonic() < deadline and self.process.poll() is None:
            for line in list(self.lines):
                match = READY.search(line)
                if match:
                    self.url = "http://127.0.0.1:" + match[1]
                    return self
            time.sleep(0.05)
        self.__exit__(None, None, None)
        raise RuntimeError("server did not start: " + self.command + "\n" + "\n".join(self.lines))

    def __exit__(self, *exc):
        if self.process.poll() is None:
            self.process.terminate()
        self.process.wait(TIMEOUT)
        for reader in self.readers:
            reader.join(TIMEOUT)
        self.process.stdout.close()
        self.process.stderr.close()


def urllib_call(url, method, path):
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        response = opener.open(urllib.request.Request(url + path, method=method), timeout=TIMEOUT)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        return response.status, response.headers.get_content_type(), response.read().decode("utf-8")


def curl_call(url, method, path):
    command = [curl_path(), "-sS", "--noproxy", "*", "--max-time", str(int(TIMEOUT)),
               "-w", "\n%{http_code} %{content_type}"]
    if method == "HEAD":
        command += ["-I", "-o", os.devnull]
    result = subprocess.run(command + [url + path], capture_output=True, text=True,
                            encoding="utf-8", timeout=TIMEOUT + 5, check=True)
    body, _, summary = result.stdout.rpartition("\n")
    status, _, media_type = summary.partition(" ")
    return int(status), media_type.split(";")[0].strip(), body


def curl_path():
    return shutil.which("curl.exe" if os.name == "nt" else "curl")


def compare(label, expected, actual):
    status, media_type, body = expected
    errors = []
    if actual[0] != status:
        errors.append("%s: expected status %d, got %d" % (label, status, actual[0]))
    if actual[1] != media_type:
        errors.append("%s: expected media type %s, got %s" % (label, media_type, actual[1]))
    if body is not None and actual[2] != body:
        errors.append("%s: unexpected body %r" % (label, actual[2]))
    return errors


def client_errors(url):
    """Run the published urllib client against the ephemeral port."""
    source = (ROOT / STEPS / "solution" / "call_service.py").read_text(encoding="utf-8")
    if source.count(BASE) != 1:
        return ["call_service.py: expected one base URL"]
    result = subprocess.run([sys.executable, "-c", source.replace(BASE, url)], capture_output=True,
                            text=True, encoding="utf-8", timeout=TIMEOUT,
                            env=dict(os.environ, PYTHONUTF8="1"))
    if result.returncode or result.stdout.strip() != CLIENT_OUTPUT:
        return ["call_service.py: unexpected output " + repr(result.stdout + result.stderr)]
    return []


def run(require_curl=None):
    if require_curl is None:
        require_curl = os.environ.get("M00_SMOKE_REQUIRE_CURL") == "1"
    clients = [("urllib", urllib_call)]
    if curl_path():
        clients.append(("curl", curl_call))
    elif require_curl:
        return 0, ["curl not found but required"]
    else:
        print("curl: unverified (not found)")
    checks, errors = 0, []
    for slug, servers in CASES.items():
        for command, requests in servers:
            with Server(command) as server:
                for name, call in clients:
                    for published, *expected in requests:
                        label = "%s %s %s" % (slug, name, published)
                        errors.extend(compare(label, expected, call(server.url, *parse_curl(published))))
                        checks += 1
                if slug == "calling-your-api":
                    errors.extend(client_errors(server.url))
                    checks += 1
            log = "\n".join(server.lines)
            if slug == "reload-and-debugging":
                checks += 1
                if '"GET /price HTTP/1.1" 500 Internal Server Error' not in log or "KeyError: 'price'" not in log:
                    errors.append(slug + ": expected access log line and traceback")
    return checks, errors


if __name__ == "__main__":
    total, problems = run()
    for problem in problems:
        print(problem, file=sys.stderr)
    print("M00 examples: %d checks; %d errors." % (total, len(problems)))
    raise SystemExit(bool(problems))
