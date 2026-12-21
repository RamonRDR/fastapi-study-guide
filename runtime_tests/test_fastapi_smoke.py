"""Runs only in the FastAPI Smoke job, after the hashed lock is installed."""
import unittest
from unittest.mock import patch

from scripts import fastapi_smoke


class FastAPISmokeTests(unittest.TestCase):
    def test_fixed_cases_pass(self):
        self.assertEqual(fastapi_smoke.run(), [])

    def test_wrong_expectation_is_reported(self):
        cases = (("/health", 200, lambda body: body == {"status": "broken"}),)
        with patch.object(fastapi_smoke, "CASES", cases):
            self.assertEqual(fastapi_smoke.run(), ["/health: unexpected body"])

    def test_wrong_status_is_reported(self):
        cases = (("/missing", 200, lambda body: True),)
        with patch.object(fastapi_smoke, "CASES", cases):
            self.assertEqual(fastapi_smoke.run(), ["/missing: expected 200, got 404"])

    def test_server_binds_loopback_only(self):
        self.assertEqual(fastapi_smoke.HOST, "127.0.0.1")


if __name__ == "__main__":
    unittest.main()
