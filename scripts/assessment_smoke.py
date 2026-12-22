"""Evidence of the quizzes, of the challenges and of the code in the mock interviews.

Requires the hashed lock in requirements/runtime.txt. Executes the code that
proves the answer of a question or the defects of a reviewed code, and the fixed cases of every challenge: all
scenarios must fail with start.py and pass with solution.py.

    python -m scripts.assessment_smoke
"""
import sys
import traceback

from scripts.assessment_pages import ROOT, load, slug
from scripts.challenge import check
from scripts.interview_pages import load as load_interviews

PRELUDE = """from typing import Annotated

import pytest
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI()
client = TestClient(app, raise_server_exceptions=False)
calls, events = [], []
"""


def question_errors(record):
    source = "\n".join([PRELUDE, *record.get("setup", []), *record.get("code", []), *record["check"]]) + "\n"
    try:
        exec(compile(source, record["id"], "exec"), {"__name__": "quiz_question"})
    except Exception:
        return [record["id"] + ": the evidence failed\n" + traceback.format_exc(limit=-2)]
    return []


def challenge_errors(record, folder):
    errors = [record["id"] + ": start.py already passes: " + name
              for name, problem in check(record, folder / "start.py") if problem is None]
    return errors + ["%s: solution.py fails: %s\n  %s" % (record["id"], name, problem)
                     for name, problem in check(record, folder / "solution.py") if problem]


def run():
    questions, challenges, _ = load()
    executed = [record for record in questions if "check" in record]
    reviews = [{**part, "id": mock["id"]} for mock in load_interviews()[1] for part in mock["parts"] if "code" in part]
    errors = [error for record in executed + reviews for error in question_errors(record)]
    errors += [error for record in challenges for error in challenge_errors(record, ROOT / "challenges" / slug(record))]
    return len(executed), len(reviews), sum(len(record["scenarios"]) for record in challenges), errors


if __name__ == "__main__":
    answers, reviews, scenarios, problems = run()
    for problem in problems:
        print(problem, file=sys.stderr)
    print("Assessments: %d answers executed, %d reviewed codes, %d challenge scenarios; %d errors."
          % (answers, reviews, scenarios, len(problems)))
    raise SystemExit(bool(problems))
