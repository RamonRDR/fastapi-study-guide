"""Published projects must show the commands and results that the smoke checks."""
import ast
import copy
import json
import re
import unittest

from scripts import project_smoke as smoke
from scripts.validate import ROOT
from scripts.validate_curriculum import LOCALES, PROJECT_SECTIONS, lesson_errors

FENCE = re.compile(r"^```([a-z]+)\n(.*?)\n```$", re.MULTILINE | re.DOTALL)
ROW = re.compile(r"(?m)^\| (.+) \| ([0-9]+) \|$")
FIXED = {"tested-service-layer": ("test_project.py", "main.py", "service.py"),
         "versioned-public-contract": ("test_project.py", "contract.json"),
         "migrations-data-evolution": ("test_project.py", "migrations/env.py", "migrations/alembic.ini",
                                       "migrations/versions/0001_create_product.py"),
         "authenticated-inventory": ("test_project.py", "users.py")}


class ProjectTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        manifest = json.loads((ROOT / "curriculum/manifest.json").read_text(encoding="utf-8"))
        cls.entries = [e for e in manifest["modules"][10]["entries"] if e["status"] == "published"]
        cls.cases = smoke.load_cases()
        cls.texts = {(e["id"].split(".", 1)[1], locale): (ROOT / e["localizedPaths"][locale]).read_text(encoding="utf-8")
                     for e in cls.entries for locale in LOCALES}

    def test_every_published_project_has_cases(self):
        self.assertEqual(list(self.cases), [e["id"].split(".", 1)[1] for e in self.entries])

    def test_commands_and_results_are_the_cases(self):
        for (slug, locale), text in self.texts.items():
            with self.subTest(slug=slug, locale=locale):
                fences = FENCE.findall(text)
                shown = [line for language, body in fences if language == "bash" for line in body.splitlines()
                         if "pytest" in line]
                self.assertEqual(shown, [smoke.command(slug, "start"), smoke.command(slug, "solution")])
                results = [body for language, body in fences if language == "text"]
                self.assertEqual(results, [self.cases[slug]["start"], self.cases[slug]["solution"]])

    def test_fences_are_identical_in_all_locales(self):
        for (slug, locale), text in self.texts.items():
            with self.subTest(slug=slug, locale=locale):
                self.assertEqual(FENCE.findall(text), FENCE.findall(self.texts[slug, "en"]))

    def test_rubric_adds_up_to_100_in_all_locales(self):
        for (slug, locale), text in self.texts.items():
            with self.subTest(slug=slug, locale=locale):
                rows = ROW.findall(text)
                self.assertEqual(sum(int(points) for _, points in rows), 100)
                self.assertEqual([points for _, points in rows], [points for _, points in ROW.findall(self.texts[slug, "en"])])

    def test_fixed_files_are_the_same_in_start_and_solution(self):
        for slug in self.cases:
            folder = ROOT / "projects" / slug
            for name in FIXED.get(slug, ("test_project.py",)):
                with self.subTest(slug=slug, name=name):
                    self.assertEqual((folder / "start" / name).read_bytes(), (folder / "solution" / name).read_bytes())
            for source in folder.glob("**/*.py"):
                ast.parse(source.read_text(encoding="utf-8"))

    def test_project_structure_is_required(self):
        entry = copy.deepcopy(self.entries[0])
        text = self.texts[entry["id"].split(".", 1)[1], "en"]
        neighbors = [self.entries[1]]
        self.assertEqual(lesson_errors(entry, "en", text, neighbors), [])
        for heading in PROJECT_SECTIONS["en"]:
            with self.subTest(heading=heading):
                self.assertTrue(lesson_errors(entry, "en", text.replace("## " + heading + "\n", "## Other\n"), neighbors))
        entry["type"] = "lesson"
        self.assertTrue(lesson_errors(entry, "en", text, neighbors))


class ProjectSmokeTests(unittest.TestCase):
    def test_summary_ignores_the_time(self):
        self.assertEqual(smoke.summary("x\n12 failed, 1 passed in 1.02s\n"), "12 failed, 1 passed")
        self.assertEqual(smoke.summary("13 passed in 61.02s (0:01:01)"), "13 passed")
        self.assertEqual(smoke.summary(""), "")

    def test_start_must_fail_and_solution_must_pass(self):
        for text in ("13 passed", "0 failed, 1 passed", "1 failed, 1 error"):
            self.assertIsNone(smoke.START.fullmatch(text), text)
        for text in ("1 failed, 12 passed", "0 passed", "1 passed, 1 skipped"):
            self.assertIsNone(smoke.SOLUTION.fullmatch(text), text)

    def test_unknown_project_is_rejected(self):
        self.assertEqual(smoke.run(["../secrets"])[0], 0)
        self.assertTrue(smoke.run(["../secrets"])[1])


if __name__ == "__main__":
    unittest.main()
