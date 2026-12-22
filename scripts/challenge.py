"""Check a challenge with the fixed cases of challenges/catalog.json.

Requires the hashed lock in requirements/runtime.txt. Runs the code of the
chosen file in this process, so use it only with code that you know.

    python -m scripts.challenge low-stock-report           check your start.py
    python -m scripts.challenge low-stock-report solution  check the published solution
"""
import json
import os
import sys
import traceback
from pathlib import Path

from scripts.assessment_pages import ROOT, load, slug

SERVICE = ROOT / "inventory-service" / "app"
FILES = ("start", "solution")


def load_app(path):
    """Run the file in a new namespace and return its application."""
    if str(SERVICE) not in sys.path:
        sys.path.insert(0, str(SERVICE))
    names = {"__name__": "challenge", "__file__": str(path)}
    exec(compile(Path(path).read_text(encoding="utf-8"), str(path), "exec"), names)
    return names["app"]


def pointer(value, path):
    """Read a JSON Pointer (RFC 6901); None when the field does not exist."""
    for part in path.split("/")[1:]:
        key = part.replace("~1", "/").replace("~0", "~")
        if not isinstance(value, dict) or key not in value:
            return None
        value = value[key]
    return value


def same(actual, expected):
    """Compare JSON values with their types: 1, 1.0 and true are different."""
    return json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)


def differences(response, expected):
    if response.status_code != expected["status"]:
        yield "status: expected %d, got %d" % (expected["status"], response.status_code)
        return
    for name, value in expected.get("headers", {}).items():
        actual = response.headers.get(name)
        if name == "content-type" and actual is not None:
            actual = actual.partition(";")[0]
        if actual != value:
            yield "header %s: expected %r, got %r" % (name, value, actual)
    if "text" in expected and response.text != expected["text"]:
        yield "body: expected %r, got %r" % (expected["text"], response.text[:300])
    if "json" in expected or "jsonAt" in expected:
        try:
            body = response.json()
        except ValueError:
            yield "body: it is not JSON: %r" % response.text[:300]
            return
        if "json" in expected and not same(body, expected["json"]):
            yield "body: expected %s, got %s" % (json.dumps(expected["json"]), json.dumps(body)[:600])
        for path, value in expected.get("jsonAt", {}).items():
            if not same(pointer(body, path), value):
                yield "%s: expected %s, got %s" % (path, json.dumps(value), json.dumps(pointer(body, path)))


def run_scenario(path, scenario):
    """Return the first difference of a scenario, or None."""
    from fastapi.testclient import TestClient

    with TestClient(load_app(path), raise_server_exceptions=False, follow_redirects=False) as client:
        for step in scenario["steps"]:
            request = dict(step["request"])
            # Bytes let a case send a header that is not ASCII.
            headers = {name: value.encode() for name, value in request.pop("headers", {}).items()}
            if "content" in request:
                headers.setdefault("Content-Type", "application/json")
            response = client.request(request.pop("method"), request.pop("path"), headers=headers, **request)
            found = list(differences(response, step["expected"]))
            if found:
                return "%s %s\n    %s" % (step["request"]["method"], step["request"]["path"], "\n    ".join(found))
    return None


def check(record, path):
    """Return, for each scenario, its name and the problem found, or None."""
    environment = record.get("environment", {})
    before = {name: os.environ.get(name) for name in environment}
    os.environ.update(environment)
    results = []
    try:
        for scenario in record["scenarios"]:
            try:
                problem = run_scenario(path, scenario)
            except Exception:
                problem = traceback.format_exc(limit=-2)
            results.append((scenario["name"], problem))
    finally:
        for name, value in before.items():
            if value is None:
                del os.environ[name]
            else:
                os.environ[name] = value
    return results


def main(arguments):
    challenges = {slug(record): record for record in load()[1]}
    name, file = (arguments + ["start"])[:2] if arguments else (None, None)
    if name not in challenges or file not in FILES or len(arguments) > 2:
        print("usage: python -m scripts.challenge NAME [start|solution]\nnames: " + ", ".join(challenges), file=sys.stderr)
        return 2
    results = check(challenges[name], ROOT / "challenges" / name / (file + ".py"))
    for scenario, problem in results:
        print("%s %s%s" % ("FAIL" if problem else "ok  ", scenario, "\n  " + problem if problem else ""))
    passed = sum(problem is None for _, problem in results)
    print("%d of %d scenarios passed." % (passed, len(results)))
    return int(passed != len(results))


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
