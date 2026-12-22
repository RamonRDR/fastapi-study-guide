"""The challenge checker must notice wrong status, headers, bodies and code."""
import copy
import os
import tempfile
import unittest
from pathlib import Path

from scripts import assessment_smoke as smoke
from scripts import challenge
from scripts.assessment_pages import ROOT, load, slug
from scripts.interview_pages import load as load_interviews


class ChallengeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.questions, cls.challenges, _ = load()
        cls.records = {slug(record): record for record in cls.challenges}

    def problems(self, name, change=None):
        record = copy.deepcopy(self.records[name])
        if change:
            change(record["scenarios"][0]["steps"][0]["expected"])
        found = challenge.check(record, ROOT / "challenges" / name / "solution.py")
        return [problem for _, problem in found if problem]

    def test_wrong_expectations_are_noticed(self):
        self.assertEqual(self.problems("price-list"), [])
        changes = {"status": lambda e: e.update(status=201), "header": lambda e: e.update(headers={"cache-control": "x"}),
                   "absent header": lambda e: e.update(headers={"cache-control": None}),
                   "body": lambda e: e["json"][0].update(price=12.9), "field": lambda e: e.update(jsonAt={"/x": 1}),
                   "text": lambda e: e.update(text="")}
        for name, change in changes.items():
            with self.subTest(change=name):
                self.assertEqual(len(self.problems("price-list", change)), 1)

    def test_types_of_json_are_compared(self):
        self.assertTrue(challenge.same({"a": 1, "b": 2}, {"b": 2, "a": 1}))
        for actual, expected in ((1, True), (1, 1.0), ("1", 1), (None, False)):
            self.assertFalse(challenge.same(actual, expected))

    def test_broken_code_is_a_failure(self):
        record = self.records["low-stock-report"]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "start.py")
            for source in ("app = (", "raise RuntimeError('broken')", "value = 1"):
                path.write_text(source, encoding="utf-8")
                with self.subTest(source=source):
                    self.assertTrue(all(problem for _, problem in challenge.check(record, path)))

    def test_environment_is_restored(self):
        self.assertNotIn("WEBHOOK_SECRET", os.environ)
        self.assertEqual(self.problems("signed-webhook"), [])
        self.assertNotIn("WEBHOOK_SECRET", os.environ)

    def test_wrong_evidence_is_noticed(self):
        record = next(record for record in self.questions if "check" in record)
        self.assertEqual(smoke.question_errors(record), [])
        self.assertEqual(len(smoke.question_errors({**record, "check": ["assert False"]})), 1)

    def test_evidence_of_a_review_depends_on_the_defect(self):
        repairs = {
            "mock.junior": [('return {"error": "not found"}', "raise HTTPException(404)")],
            "mock.mid": [("LIKE '%{q}%'\"))", 'LIKE :q"), {"q": f"%{q}%"})')],
            "mock.senior": [("quantity = :quantity", "quantity = quantity - :quantity"),
                            ("quantity - order.quantity", "order.quantity")],
        }
        for mock in load_interviews()[1]:
            review = {**next(part for part in mock["parts"] if "code" in part), "id": mock["id"]}
            code = "\n".join(review["code"])
            for defect, repair in repairs.pop(mock["id"]):
                self.assertIn(defect, code)
                code = code.replace(defect, repair)
            with self.subTest(mock=mock["id"]):
                self.assertEqual(smoke.question_errors(review), [])
                self.assertEqual(len(smoke.question_errors({**review, "code": code.split("\n")})), 1)

    def test_start_that_passes_is_an_error(self):
        name = "price-list"
        with tempfile.TemporaryDirectory() as folder:
            source = (ROOT / "challenges" / name / "solution.py").read_text(encoding="utf-8")
            for file in ("start.py", "solution.py"):
                Path(folder, file).write_text(source, encoding="utf-8")
            self.assertEqual(len(smoke.challenge_errors(self.records[name], Path(folder))), 2)

    def test_arguments(self):
        for arguments in ([], ["unknown"], ["price-list", "other"], ["price-list", "start", "x"]):
            self.assertEqual(challenge.main(arguments), 2)


if __name__ == "__main__":
    unittest.main()
