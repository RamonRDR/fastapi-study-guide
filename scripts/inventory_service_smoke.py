"""Inventory Service fixed contract cases (ADR-0004, ADR-0005, ADR-0008).

Requires the hashed lock in requirements/runtime.txt. Starts the service
with uvicorn on 127.0.0.1 and an ephemeral port, sends each fixed case with
urllib (proxies bypassed) and compares status, media type, selected headers
and the JSON body. Learner code is never executed.
"""
import importlib.util
import json
import socket
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SERVICE = ROOT / "inventory-service" / "app" / "main.py"
CASES = ROOT / "tests" / "fixtures" / "inventory-service" / "contract-cases.json"
HOST = "127.0.0.1"
TIMEOUT = 10.0
CASE_KEYS = {"name", "method", "path", "status", "mediaType", "headers", "body", "bodyPaths"}


def load_service():
    spec = importlib.util.spec_from_file_location("inventory_service_main", SERVICE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key: " + key)
        result[key] = value
    return result


def load_cases(path=CASES):
    data = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    if set(data) != {"contractVersion", "cases"}:
        raise ValueError("unexpected contract case document keys")
    for case in data["cases"]:
        if not {"name", "method", "path", "status", "mediaType"} <= set(case) <= CASE_KEYS:
            raise ValueError("invalid contract case: " + str(case.get("name")))
        if ("body" in case) == ("bodyPaths" in case):
            raise ValueError(case["name"] + ": exactly one of body or bodyPaths")
    return data["cases"]


def same_json(a, b):
    # bool is an int in Python; compare JSON text so true never equals 1.
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def lookup(body, dotted):
    value = body
    for part in dotted.split("."):
        if not isinstance(value, dict) or part not in value:
            return KeyError
        value = value[part]
    return value


def check(case, status, media_type, headers, raw):
    name = case["name"]
    if status != case["status"]:
        return ["%s: expected status %d, got %d" % (name, case["status"], status)]
    errors = []
    if media_type != case["mediaType"]:
        errors.append("%s: expected media type %s, got %s" % (name, case["mediaType"], media_type))
    for header, expected in case.get("headers", {}).items():
        if headers.get(header) != expected:
            errors.append("%s: header %s is %r" % (name, header, headers.get(header)))
    try:
        body = json.loads(raw, object_pairs_hook=unique_object)
    except ValueError:
        return errors + [name + ": invalid JSON body"]
    if "body" in case and not same_json(body, case["body"]):
        errors.append(name + ": unexpected body")
    for dotted, expected in case.get("bodyPaths", {}).items():
        value = lookup(body, dotted)
        if value is KeyError or not same_json(value, expected):
            errors.append("%s: body path %s mismatch" % (name, dotted))
    return errors


def call(opener, base, case):
    request = urllib.request.Request(base + case["path"], method=case["method"])
    try:
        with opener.open(request, timeout=TIMEOUT) as response:
            return response.status, response.headers.get_content_type(), response.headers, response.read()
    except urllib.error.HTTPError as error:
        with error:
            return error.code, error.headers.get_content_type(), error.headers, error.read()


class LoopbackServer:
    """Run an ASGI app with uvicorn on 127.0.0.1 and an ephemeral port."""

    def __init__(self, app):
        import uvicorn

        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind((HOST, 0))
        self.host, self.port = self.sock.getsockname()[:2]
        self.server = uvicorn.Server(uvicorn.Config(app, log_level="warning", lifespan="on"))
        self.thread = threading.Thread(target=self.server.run, kwargs={"sockets": [self.sock]}, daemon=True)

    @property
    def url(self):
        return "http://%s:%d" % (self.host, self.port)

    def __enter__(self):
        self.thread.start()
        deadline = time.monotonic() + TIMEOUT
        while not self.server.started:
            if not self.thread.is_alive() or time.monotonic() > deadline:
                self.__exit__(None, None, None)
                raise RuntimeError("server did not start on " + HOST)
            time.sleep(0.05)
        return self

    def __exit__(self, *exc):
        self.server.should_exit = True
        self.thread.join(TIMEOUT)
        self.sock.close()


def run():
    service = load_service()
    cases = load_cases()
    errors = []
    # Loopback must never go through a proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with LoopbackServer(service.create_app()) as server:
        for case in cases:
            errors.extend(check(case, *call(opener, server.url, case)))
    return cases, errors


if __name__ == "__main__":
    try:
        cases, problems = run()
    except (RuntimeError, ValueError, OSError) as exc:
        cases, problems = [], ["inventory service smoke error: " + str(exc)]
    for problem in problems:
        print(problem, file=sys.stderr)
    print("Inventory Service contract: %d cases; %d errors." % (len(cases), len(problems)))
    raise SystemExit(bool(problems))
