"""Runs only in the FastAPI Smoke job, after the hashed lock is installed."""
import json
import tempfile
import unittest
import urllib.request
from pathlib import Path

from scripts import inventory_service_smoke as smoke

service = smoke.load_service()


class InventoryServiceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = smoke.load_cases()
        cls.opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def setUp(self):
        self.server = smoke.LoopbackServer(service.create_app()).__enter__()

    def tearDown(self):
        self.server.__exit__(None, None, None)

    def fetch(self, case):
        return smoke.call(self.opener, self.server.url, case)

    def test_binds_loopback_only(self):
        self.assertEqual(service.HOST, "127.0.0.1")
        self.assertEqual(self.server.host, "127.0.0.1")

    def test_contract_cases_pass(self):
        for case in self.cases:
            with self.subTest(case=case["name"]):
                self.assertEqual(smoke.check(case, *self.fetch(case)), [])

    def test_contract_cases_cover_success_and_errors(self):
        self.assertEqual(sorted({case["status"] for case in self.cases}), [200, 404, 405, 422])
        names = [case["name"] for case in self.cases]
        self.assertEqual(len(names), len(set(names)))

    def test_wrong_body_status_and_header_are_reported(self):
        case = dict(self.cases[0], body={"status": "broken", "serviceVersion": "0.1.0"})
        self.assertEqual(smoke.check(case, *self.fetch(case)), ["health: unexpected body"])
        case = dict(self.cases[0], status=201)
        self.assertEqual(smoke.check(case, *self.fetch(case)), ["health: expected status 201, got 200"])
        case = dict(self.cases[0], headers={"Allow": "GET"})
        self.assertEqual(smoke.check(case, *self.fetch(case)), ["health: header Allow is None"])

    def test_body_path_mismatch_is_reported(self):
        case = next(c for c in self.cases if "bodyPaths" in c)
        broken = dict(case, bodyPaths={"info.version": "9.9.9", "info.missing": 1})
        self.assertEqual(smoke.check(broken, *self.fetch(broken)),
                         ["openapi-document: body path info.version mismatch",
                          "openapi-document: body path info.missing mismatch"])

    def test_openapi_lists_read_only_operations(self):
        document = json.loads(self.fetch({"method": "GET", "path": "/openapi.json"})[3])
        operations = {path: sorted(methods) for path, methods in document["paths"].items()}
        self.assertEqual(operations, {"/health": ["get"], "/products": ["get"], "/products/{sku}": ["get"]})

    def test_case_document_rejects_duplicates_and_ambiguity(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "cases.json"
            path.write_text('{"contractVersion": "0.1.0", "contractVersion": "0.1.0", "cases": []}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
                smoke.load_cases(path)
            case = dict(self.cases[0], bodyPaths={"status": "ok"})
            path.write_text(json.dumps({"contractVersion": "0.1.0", "cases": [case]}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "exactly one of body or bodyPaths"):
                smoke.load_cases(path)

    def test_dataset_rejects_duplicate_sku_and_bad_values(self):
        product = {"id": 1, "sku": "CBL-001", "name": "Cable", "category": "cables", "priceCents": 1, "quantity": 1}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "inventory.json"
            path.write_text(json.dumps({"products": [product, dict(product, id=2)]}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate SKU"):
                service.load_products(path)
            path.write_text(json.dumps({"products": [dict(product, quantity=-1)]}), encoding="utf-8")
            with self.assertRaises(ValueError):
                service.load_products(path)

    def test_command_line_has_no_host_option(self):
        with self.assertRaises(SystemExit):
            service.main(["--host", "0.0.0.0"])


if __name__ == "__main__":
    unittest.main()
