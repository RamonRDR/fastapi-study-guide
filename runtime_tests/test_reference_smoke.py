"""The reference smoke must notice wrong examples, options and commands."""
import unittest

from scripts import reference_smoke as smoke


class ReferenceSmokeTests(unittest.TestCase):
    def test_wrong_signature(self):
        entry = {"id": "x.y", "object": "fastapi.Query", "signature": "Query(ge=..., le=...)"}
        self.assertEqual(smoke.signature_errors(entry), [])
        for change in ({"signature": "Query(minimum=...)"}, {"object": "fastapi.Unknown"}, {"signature": "Query("}):
            with self.subTest(change=change):
                self.assertEqual(len(smoke.signature_errors({**entry, **change})), 1)

    def test_wrong_example(self):
        self.assertEqual(smoke.example_errors({"id": "x.y", "example": ["assert 1 == 1"]}), [])
        self.assertEqual(len(smoke.example_errors({"id": "x.y", "example": ["assert 1 == 2"]})), 1)
        self.assertEqual(smoke.pytest_errors([{"example": ["def test_a():", "    assert True"]}]), [])
        self.assertEqual(len(smoke.pytest_errors([{"example": ["def test_a():", "    assert False"]}])), 1)

    def test_wrong_command(self):
        entry = {"id": "x.y", "example": ["python -m uvicorn main:app --port 8000"], "options": {"port": "8000"}}
        self.assertEqual(smoke.command_errors(entry), [])
        for change in ({"options": {"port": "80"}}, {"example": ["python -m uvicorn main:app --unknown"]},
                       {"example": ["python -m uvicorn main:app --app-dir inventory-service/app"]},
                       {"example": ["python -m http.server"]}):
            with self.subTest(change=change):
                self.assertEqual(len(smoke.command_errors({**entry, **change})), 1)


if __name__ == "__main__":
    unittest.main()
