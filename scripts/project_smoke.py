"""Fixed tests of the practical projects, run as published.

Requires the hashed lock in requirements/runtime.txt. projects/cases.json keeps,
for each project, the summary that pytest prints for start (the tests must fail
before the work) and for solution (all must pass). Project Markdown is never
executed.

    python -m scripts.project_smoke [slug ...]
"""
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = "projects/cases.json"
SLUG = re.compile(r"[a-z][a-z0-9-]*")
START = re.compile(r"[1-9][0-9]* failed(?:, [1-9][0-9]* passed)?")
SOLUTION = re.compile(r"[1-9][0-9]* passed")
TIMEOUT = 240
WORKERS = 4


def load_cases(root=ROOT):
    cases = json.loads((root / CASES).read_text(encoding="utf-8"))
    for slug, case in cases.items():
        if not SLUG.fullmatch(slug) or set(case) != {"start", "solution"} or \
                not START.fullmatch(case["start"]) or not SOLUTION.fullmatch(case["solution"]):
            raise ValueError("unexpected project case: " + slug)
    return cases


def command(slug, folder):
    return "python -m pytest -q projects/%s/%s" % (slug, folder)


def summary(output):
    """Return the last line of pytest without the time."""
    lines = output.strip().splitlines()
    return re.sub(r" in [0-9.]+s(?: \([0-9:]+\))?$", "", lines[-1]) if lines else ""


def run_project(slug, folder, expected):
    environment = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTEST_ADDOPTS="-p no:cacheprovider")
    result = subprocess.run([sys.executable] + command(slug, folder).split()[1:], cwd=ROOT, env=environment, text=True,
                            encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=TIMEOUT)
    actual, code = summary(result.stdout), 0 if folder == "solution" else 1
    if actual == expected and result.returncode == code:
        return []
    return ["%s/%s: expected %r with exit code %d, got %r with %d\n%s"
            % (slug, folder, expected, code, actual, result.returncode, result.stdout[-3000:])]


def run(selected=None):
    cases = load_cases()
    if set(selected or ()) - set(cases):
        return 0, ["unknown project: " + ", ".join(sorted(set(selected) - set(cases)))]
    jobs = [(slug, folder, cases[slug][folder]) for slug in (selected or cases) for folder in ("start", "solution")]
    if not jobs:
        return 0, ["no project cases found"]
    with ThreadPoolExecutor(WORKERS) as pool:
        return len(jobs), [error for found in pool.map(lambda job: run_project(*job), jobs) for error in found]


if __name__ == "__main__":
    total, problems = run(sys.argv[1:])
    for problem in problems:
        print(problem, file=sys.stderr)
    print("Practical projects: %d test runs; %d errors." % (total, len(problems)))
    raise SystemExit(bool(problems))
