"""Quiz and challenge catalogs, their pages and the deterministic grading."""
import ast
import builtins
import copy
import re
import unittest

from scripts import assessment_pages as assessment
from scripts.quiz import grade, main
from scripts.validate import ROOT


class AssessmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.questions, cls.challenges, cls.known = assessment.load()

    def test_approved_inventory(self):
        self.assertEqual((len(self.questions), len(self.challenges)), (36, 12))
        folders = {path.name for path in (ROOT / "challenges").iterdir() if path.is_dir()}
        self.assertEqual(folders, {assessment.slug(record) for record in self.challenges})
        for folder in folders:
            for name in ("start.py", "solution.py"):
                self.assertTrue((ROOT / "challenges" / folder / name).is_file(), folder)

    def test_pages_match_the_catalogs(self):
        self.assertEqual(len(assessment.pages()), 12)
        self.assertEqual(assessment.outdated(), [])

    def test_code_and_answers_are_identical_in_all_locales(self):
        pages = assessment.pages()
        for slug in ("quiz-junior", "quiz-mid", "quiz-senior", "challenges"):
            shown = [pages[path] for path in self.known["m12." + slug]["localizedPaths"].values()]
            for pattern in (r"(?ms)^```.*?^```$", r"(?m)^\*\*\d+\. [A-D]\*\*"):
                found = [re.findall(pattern, text) for text in shown]
                self.assertEqual(found, [found[0]] * 3)

    def test_shown_code_defines_its_names(self):
        # The page says that only app and the imports were left out, so nothing else may come from the hidden parts.
        given = {"app", "Annotated", "Depends", "Field", "Header", "HTTPException", "BaseModel"} | set(dir(builtins))
        for record in self.questions:
            tree = ast.parse("\n".join(record.get("code", [])))
            nodes = list(ast.walk(tree))
            defined = {node.name for node in nodes if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))}
            defined |= {node.arg for node in nodes if isinstance(node, ast.arg)}
            defined |= {node.id for node in nodes if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store)}
            used = {node.id for node in nodes if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)}
            with self.subTest(question=record["id"]):
                self.assertEqual(used - defined - given, {"Note"} if "setup" in record else set())

    def test_answers_are_balanced(self):
        for level in assessment.LEVELS:
            answers = [record["answer"] for record in self.questions if record["level"] == level]
            self.assertEqual([answers.count(letter) for letter in assessment.LETTERS], [3, 3, 3, 3])

    def test_grading(self):
        for level, short in assessment.LEVELS.items():
            key = "".join(record["answer"] for record in self.questions if record["level"] == level)
            self.assertEqual(grade(short, key.lower(), self.questions), (12, []))
            changed = ("B" if key[0] == "A" else "A") + key[1:]
            self.assertEqual(grade(short, changed, self.questions), (11, [1]))
        for answers in ("", "ABCD", "ABCDABCDABCE", "ABCDABCDABCDA"):
            with self.subTest(answers=answers), self.assertRaises(ValueError):
                grade("junior", answers, self.questions)
        self.assertEqual(main(["expert", "ABCDABCDABCD"]), 2)

    def test_invalid_quizzes_are_rejected(self):
        cases = {
            "missing question": lambda q: q.pop(),
            "duplicate ID": lambda q: q[1].update(id=q[0]["id"]),
            "wrong order": lambda q: q.insert(0, q.pop()),
            "invalid answer": lambda q: q[0].update(answer="E"),
            "three options": lambda q: q[0]["options"].pop(),
            "equal options": lambda q: q[0]["options"].__setitem__(1, q[0]["options"][0]),
            "missing locale": lambda q: q[0]["question"].pop("es"),
            "unknown lesson": lambda q: q[0].update(lesson="m01.unknown"),
            "invalid difficulty": lambda q: q[0].update(difficulty="hard"),
            "extra field": lambda q: q[0].update(note="x"),
        }
        self.rejects(cases, self.questions, assessment.check_quizzes)

    def test_invalid_challenges_are_rejected(self):
        cases = {
            "missing challenge": lambda c: c.pop(),
            "invalid ID": lambda c: c[0].update(id="challenge.Low"),
            "unsafe folder": lambda c: c[0].update(id="challenge.../x"),
            "one scenario": lambda c: c[0].update(scenarios=c[0]["scenarios"][:1]),
            "step without status": lambda c: c[0]["scenarios"][0]["steps"][0]["expected"].pop("status"),
            "unknown expectation": lambda c: c[0]["scenarios"][0]["steps"][0]["expected"].update(regex=".*"),
            "no requirements": lambda c: c[0].update(requirements=[]),
            "missing locale": lambda c: c[0]["task"].pop("pt-BR"),
        }
        self.rejects(cases, self.challenges, assessment.check_challenges)

    def rejects(self, cases, records, function):
        self.assertTrue(function(copy.deepcopy(records), self.known))
        for name, change in cases.items():
            changed = copy.deepcopy(records)
            change(changed)
            with self.subTest(case=name), self.assertRaises(ValueError):
                function(changed, self.known)


if __name__ == "__main__":
    unittest.main()
