"""The bank of interview questions, its rubrics and its pages."""
import copy
import unittest

from scripts import interview_pages as interview


class InterviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.questions, cls.known = interview.load()

    def test_approved_inventory(self):
        self.assertEqual(len(self.questions), 24)
        self.assertEqual([record["level"] for record in self.questions],
                         ["junior"] * 8 + ["mid-level"] * 8 + ["senior"] * 8)

    def test_pages_match_the_bank(self):
        self.assertEqual(interview.outdated(), [])

    def test_questions_and_answers_are_separate(self):
        for locale, text in zip(interview.LOCALES, interview.pages().values()):
            practice, answers = text.split("\n## %s\n" % interview.TEXTS[locale]["answers"])
            for record in self.questions:
                self.assertIn(record["question"][locale], practice)
                self.assertNotIn(record["answer"][locale], practice)
                self.assertIn(record["answer"][locale], answers)
                self.assertIn(record["followUp"][locale], answers)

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
