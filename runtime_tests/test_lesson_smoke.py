"""Runs only in the FastAPI Smoke job, after the hashed lock is installed."""
import copy
import unittest
from unittest.mock import patch

from scripts import lesson_smoke as smoke


class LessonSmokeTests(unittest.TestCase):
    def test_wrong_body_is_reported_by_each_client(self):
        cases = {"path-operations": copy.deepcopy(smoke.load_cases("m01")["path-operations"][:1])}
        cases["path-operations"][0]["requests"][0]["body"] = "wrong"
        with patch.object(smoke, "load_cases", return_value=cases), \
                patch.object(smoke, "curl_path", return_value=None):
            checks, errors = smoke.run(["m01"], require_curl=False)
        self.assertEqual(checks, len(cases["path-operations"][0]["requests"]))
        self.assertEqual(len(errors), 1)
        self.assertIn("unexpected body", errors[0])

    def test_unexpected_migration_output_is_reported_once(self):
        run = "python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini current"
        cases = {"alembic-migrations": [{"commands": [{"run": run, "output": "wrong"}]}]}
        with patch.object(smoke, "load_cases", return_value=cases):
            checks, errors = smoke.run(["m05"], require_curl=False)
        self.assertEqual((checks, len(errors)), (1, 1))
        self.assertIn("unexpected output", errors[0])

    def test_required_curl_and_empty_selection_fail_closed(self):
        with patch.object(smoke, "curl_path", return_value=None):
            self.assertEqual(smoke.run(["m01"], require_curl=True), (0, ["curl not found but required"]))
        with patch.object(smoke, "modules", return_value=[]):
            self.assertEqual(smoke.run([], require_curl=False), (0, ["no lesson cases found"]))


if __name__ == "__main__":
    unittest.main()
