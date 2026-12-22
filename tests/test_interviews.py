"""The interview questions, the mocks, their rubrics and their pages."""
import copy
import unittest

from scripts import interview_pages as interview


class InterviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.questions, cls.mocks, cls.known = interview.load()

    def test_approved_inventory(self):
        self.assertEqual(len(self.questions), 24)
        self.assertEqual([record["level"] for record in self.questions],
                         ["junior"] * 8 + ["mid-level"] * 8 + ["senior"] * 8)

    def test_pages_match_the_catalogs(self):
        self.assertEqual(len(interview.pages()), 12)
        self.assertEqual(interview.outdated(), [])

    def test_questions_and_answers_are_separate(self):
        for locale, text in ((locale, interview.pages()[path]) for locale, path in
                             self.known["m12.technical-questions"]["localizedPaths"].items()):
            practice, answers = text.split("\n## %s\n" % interview.TEXTS[locale]["answers"])
            for record in self.questions:
                self.assertIn(record["question"][locale], practice)
                self.assertNotIn(record["answer"][locale], practice)
                self.assertIn(record["answer"][locale], answers)
                self.assertIn(record["followUp"][locale], answers)

    def test_mocks_keep_the_criteria_private(self):
        self.assertEqual([mock["minutes"] for mock in self.mocks], [30, 45, 60])
        pages = interview.pages()
        for mock in self.mocks:
            paths = self.known["m12.mock-" + interview.LEVELS[mock["level"]]]["localizedPaths"]
            for locale in interview.LOCALES:
                shared, private = pages[paths[locale]].split("\n## %s\n" % interview.MOCK_TEXTS[locale]["private"])
                for text in (text[locale] for part in mock["parts"] for text in part["criteria"]):
                    self.assertNotIn(text, shared)
                    self.assertIn(text, private)

    def test_invalid_mocks_are_rejected(self):
        cases = {
            "missing mock": lambda m: m.pop(),
            "wrong time": lambda m: m[0]["parts"][0].update(minutes=4),
            "other total": lambda m: (m[0].update(minutes=31), m[0]["parts"][0].update(minutes=4)),
            "missing part": lambda m: m[0]["parts"].pop(),
            "question of another level": lambda m: m[0]["parts"][1].update(questions=["question.async-or-def"]),
            "repeated question": lambda m: m[0]["parts"][1]["questions"].append(m[0]["parts"][1]["questions"][0]),
            "code without evidence": lambda m: m[0]["parts"][2].pop("check"),
            "part without criteria": lambda m: m[0]["parts"][3].update(criteria=[]),
            "missing locale": lambda m: m[0]["parts"][3]["task"].pop("es"),
        }
        self.assertTrue(interview.check_mocks(copy.deepcopy(self.mocks), self.questions))
        for name, change in cases.items():
            changed = copy.deepcopy(self.mocks)
            change(changed)
            with self.subTest(case=name), self.assertRaises(ValueError):
                interview.check_mocks(changed, self.questions)

    def test_locales_are_different_texts(self):
        for record in self.questions:
            for text in (record["question"], record["answer"], record["followUp"], *record["criteria"]):
                self.assertEqual(len(set(text.values())), 3, record["id"])

    def test_invalid_banks_are_rejected(self):
        cases = {
            "missing question": lambda q: q.pop(),
            "duplicate ID": lambda q: q[1].update(id=q[0]["id"]),
            "wrong order": lambda q: q.insert(0, q.pop()),
            "two criteria": lambda q: q[0]["criteria"].pop(),
            "missing locale": lambda q: q[0]["answer"].pop("es"),
            "empty text": lambda q: q[0]["followUp"].update(en=""),
            "unknown lesson": lambda q: q[0].update(lesson="m01.unknown"),
            "automatic grade": lambda q: q[0].update(score=6),
        }
        self.assertTrue(interview.check_questions(copy.deepcopy(self.questions), self.known))
        for name, change in cases.items():
            changed = copy.deepcopy(self.questions)
            change(changed)
            with self.subTest(case=name), self.assertRaises(ValueError):
                interview.check_questions(changed, self.known)


if __name__ == "__main__":
    unittest.main()
