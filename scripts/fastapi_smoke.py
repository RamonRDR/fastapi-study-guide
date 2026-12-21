"""Fixed loopback smoke for the pinned FastAPI stack (ADR-0003, ADR-0004).

Requires the hashed lock in requirements/runtime.txt. Starts a minimal,
fixed application with uvicorn on 127.0.0.1 and an ephemeral port, then
checks exact status, media type and JSON body with urllib. Learner code is
never executed; the server stops when the checks finish.
"""
import json
import socket
import sys
import threading
import time
import urllib.error
import urllib.request

HOST = "127.0.0.1"
TIMEOUT = 10.0


def build_app():
    from fastapi import FastAPI

    app = FastAPI(title="FastAPI Study Guide smoke", version="0.0.0")

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/items/{item_id}")
    def read_item(item_id: int):
        return {"id": item_id, "name": "Example item"}

    return app


def fetch(opener, url):
    try:
        with opener.open(url, timeout=TIMEOUT) as response:
            return response.status, response.headers.get_content_type(), response.read()
    except urllib.error.HTTPError as error:
        with error:
            return error.code, error.headers.get_content_type(), error.read()


# (path, status, JSON check). Bodies are parsed, so key order is not asserted.
CASES = (
    ("/health", 200, lambda body: body == {"status": "ok"}),
    ("/items/7", 200, lambda body: body == {"id": 7, "name": "Example item"}),
    ("/items/abc", 422, lambda body: isinstance(body.get("detail"), list)
     and body["detail"] and body["detail"][0].get("loc") == ["path", "item_id"]),
    ("/missing", 404, lambda body: body == {"detail": "Not Found"}),
    ("/openapi.json", 200, lambda body: body.get("openapi", "").startswith("3.1")
     and body.get("info", {}).get("title") == "FastAPI Study Guide smoke"
     and "/items/{item_id}" in body.get("paths", {})),
)


def run():
    import fastapi
    import uvicorn

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((HOST, 0))
    port = sock.getsockname()[1]
    config = uvicorn.Config(build_app(), log_level="warning", lifespan="on")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
    thread.start()
    errors = []
    try:
        deadline = time.monotonic() + TIMEOUT
        while not server.started:
            if not thread.is_alive() or time.monotonic() > deadline:
                return ["server did not start on " + HOST]
            time.sleep(0.05)
        # Loopback must never go through a proxy.
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        base = "http://%s:%d" % (HOST, port)
        for path, status, check in CASES:
            got_status, media_type, raw = fetch(opener, base + path)
            if got_status != status:
                errors.append("%s: expected %d, got %d" % (path, status, got_status))
                continue
            if media_type != "application/json":
                errors.append("%s: unexpected media type %s" % (path, media_type))
                continue
            try:
                body = json.loads(raw)
            except ValueError:
                errors.append(path + ": invalid JSON")
                continue
            if not check(body):
                errors.append(path + ": unexpected body")
    finally:
        server.should_exit = True
        thread.join(TIMEOUT)
        sock.close()
    print("FastAPI %s, uvicorn %s, Python %s" % (
        fastapi.__version__, uvicorn.__version__, sys.version.split()[0]))
    return errors


if __name__ == "__main__":
    problems = run()
    for problem in problems:
        print(problem, file=sys.stderr)
    print("FastAPI smoke: %d cases; %d errors." % (len(CASES), len(problems)))
    raise SystemExit(bool(problems))
