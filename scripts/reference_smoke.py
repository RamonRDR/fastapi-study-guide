"""Examples of the FastAPI reference, executed.

Requires the hashed lock in requirements/runtime.txt. Runs every Python example
of reference/catalog.json, checks that the documented object and options exist
in the locked version, and reads each uvicorn command with the parser of
uvicorn, without starting a server.

    python -m scripts.reference_smoke
"""
import ast
import importlib
import inspect
import os
import shlex
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

from scripts.reference_pages import COMMANDS, ROOT, load

TIMEOUT = 120
LOAD_APP = "import sys; from uvicorn.importer import import_from_string as load; load(sys.argv[1])"
# Their other options are only **kwargs, so the signature cannot confirm them; the examples use them.
OPEN_OPTIONS = {"pytest.raises", "sqlalchemy.create_engine"}


def resolve(name):
    """Return the object of a dotted name, such as fastapi.FastAPI.get."""
    parts = name.split(".")
    for size in range(len(parts) - 1, 0, -1):
        try:
            found = importlib.import_module(".".join(parts[:size]))
        except ModuleNotFoundError:
            continue
        for part in parts[size:]:
            found = getattr(found, part)
        return found
    raise ImportError(name)


def signature_errors(entry):
    """Compare the options shown in the signature with the real parameters."""
    if "object" not in entry:
        return []
    try:
        found = resolve(entry["object"])
    except (ImportError, AttributeError):
        return [entry["id"] + ": the object does not exist: " + entry["object"]]
    try:
        call = getattr(ast.parse(entry["signature"].removeprefix("@")).body[0], "value", None)
    except SyntaxError:
        return [entry["id"] + ": the signature is not valid Python"]
    if not isinstance(call, ast.Call) or getattr(call.func, "id", None) != entry["object"].rpartition(".")[2]:
        return []
    if hasattr(found, "__required_keys__"):  # A TypedDict, such as ConfigDict.
        return ["%s: %s has no key %s" % (entry["id"], entry["object"], keyword.arg)
                for keyword in call.keywords if keyword.arg not in found.__annotations__]
    parameters = inspect.signature(found).parameters
    if entry["object"] in OPEN_OPTIONS:
        return []
    return ["%s: %s has no option %s" % (entry["id"], entry["object"], keyword.arg)
            for keyword in call.keywords if keyword.arg not in parameters]


def example_errors(entry):
    source = "\n".join(entry["example"]) + "\n"
    try:
        exec(compile(source, entry["id"], "exec"), {"__name__": "reference_example"})
    except Exception:
        return [entry["id"] + ": the example failed\n" + traceback.format_exc(limit=-2)]
    return []


def pytest_errors(entries):
    """Run the examples that are tests with pytest, each one in its own file."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        for number, entry in enumerate(entries):
            Path(folder, "test_reference_%d.py" % number).write_text("\n".join(entry["example"]) + "\n", encoding="utf-8")
        environment = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
        result = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", folder], cwd=folder,
                                env=environment, text=True, encoding="utf-8", stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, timeout=TIMEOUT)
    collected = sum(line.startswith("def test_") for entry in entries for line in entry["example"])
    if result.returncode or not collected:
        return ["pytest examples failed\n" + result.stdout[-3000:]]
    return []


def command_errors(entry):
    """Read a command with the parser of uvicorn and compare the options."""
    words = shlex.split("\n".join(entry["example"]))
    if words[:3] != ["python", "-m", "uvicorn"] or "main:app" not in words:
        return [entry["id"] + ": unsupported command"]
    parser = importlib.import_module("uvicorn.main").main
    try:
        options = parser.make_context("uvicorn", words[3:]).params
    except Exception as error:
        return ["%s: uvicorn refuses the command: %r" % (entry["id"], error)]
    if "--app-dir" in words:  # The command names a folder of this repository, so its application must load.
        loaded = subprocess.run([sys.executable, "-c", LOAD_APP, options["app"]], cwd=ROOT / options["app_dir"],
                                env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONPATH="."),
                                text=True, encoding="utf-8", capture_output=True, timeout=TIMEOUT)
        if loaded.returncode:
            return [entry["id"] + ": the application does not load\n" + loaded.stderr[-500:]]
    return ["%s: option %s is %r" % (entry["id"], name, options.get(name))
            for name, value in entry["options"].items() if str(options.get(name)) != value]


def run():
    categories, _ = load()
    entries = [entry for group in categories.values() for entry in group]
    errors, tests = [], []
    for entry in entries:
        errors += signature_errors(entry)
        if entry["id"].startswith(COMMANDS + "."):
            errors += command_errors(entry)
        elif any(line.startswith("def test_") for line in entry["example"]):
            tests.append(entry)
        else:
            errors += example_errors(entry)
    return len(entries), errors + (pytest_errors(tests) if tests else [])


if __name__ == "__main__":
    total, problems = run()
    for problem in problems:
        print(problem, file=sys.stderr)
    print("Reference examples: %d entries; %d errors." % (total, len(problems)))
    raise SystemExit(bool(problems))
