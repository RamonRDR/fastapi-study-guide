"""Runs only in the FastAPI Smoke job, after the hashed lock is installed."""
import copy
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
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

    def test_failing_tests_are_reported_without_the_time(self):
        run = "python -m pytest -q inventory-service/steps/m07/examples/test_products.py"
        self.assertEqual(smoke.run_command(run, {}), ".... [100%]\n4 passed")
        self.assertIn("exit code 4", smoke.run_command(run.replace("test_products", "test_missing"), {}))

    def test_measure_script_prints_the_latency(self):
        steps = "inventory-service/steps/m08/examples"
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
            command = "python -m uvicorn slow_queries:app --app-dir " + steps + " --host 127.0.0.1 --port 8000"
            with smoke.Server(command, smoke.database_environment(folder)) as server:
                source = (smoke.ROOT / steps / "measure.py").read_text(encoding="utf-8").replace(smoke.BASE, server.url)
                result = subprocess.run([sys.executable, "-c", source, "/fast"], capture_output=True, text=True, timeout=60)
        self.assertRegex(result.stdout, r"^/fast: median [0-9.]+ ms, p95 [0-9.]+ ms, maximum [0-9.]+ ms\n$", result.stderr)

    def test_contracting_fills_rows_written_by_an_old_server(self):
        run = "python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini upgrade "
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
            extra = smoke.database_environment(folder)
            smoke.run_command(run + "0002", extra)
            with closing(sqlite3.connect(Path(folder) / "lesson.db")) as database:
                database.execute("INSERT INTO product (name, price) VALUES ('Old server', 24.9)")
                database.commit()
            self.assertNotIn("exit code", smoke.run_command(run + "0003", extra))
            with closing(sqlite3.connect(Path(folder) / "lesson.db")) as database:
                rows = database.execute("SELECT name, price_cents FROM product ORDER BY id").fetchall()
        self.assertEqual(rows, [("USB-C cable 1 m", 1290), ("Desk lamp", 8990), ("Old server", 2490)])

    def test_required_curl_and_empty_selection_fail_closed(self):
        with patch.object(smoke, "curl_path", return_value=None):
            self.assertEqual(smoke.run(["m01"], require_curl=True), (0, ["curl not found but required"]))
        with patch.object(smoke, "modules", return_value=[]):
            self.assertEqual(smoke.run([], require_curl=False), (0, ["no lesson cases found"]))


if __name__ == "__main__":
    unittest.main()
