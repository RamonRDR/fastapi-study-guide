"""Runs only in the FastAPI Smoke job, after the hashed lock is installed."""
import unittest
from unittest.mock import patch

from scripts import m00_smoke as smoke


class M00SmokeTests(unittest.TestCase):
    def test_wrong_expectations_are_reported(self):
        cases = {"first-application": ((smoke.SOLUTION, (
            ("curl -i http://127.0.0.1:8000/health", 200, smoke.JSON, '{"status":"broken"}'),)),)}
        with patch.object(smoke, "CASES", cases), patch.object(smoke, "curl_path", return_value=None):
            checks, errors = smoke.run(require_curl=False)
        self.assertEqual(checks, 1)
        self.assertEqual(len(errors), 1)
        self.assertIn("unexpected body", errors[0])

    def test_server_that_cannot_start_is_reported(self):
        with self.assertRaisesRegex(RuntimeError, "server did not start"):
            with smoke.Server(smoke.SOLUTION.replace("main:app", "missing_module:app")):
                pass

    def test_required_curl_fails_closed(self):
        with patch.object(smoke, "curl_path", return_value=None):
            self.assertEqual(smoke.run(require_curl=True), (0, ["curl not found but required"]))


if __name__ == "__main__":
    unittest.main()
