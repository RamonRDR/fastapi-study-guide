"""The reference pages are generated from the catalog and link to the lessons."""
import ast
import copy
import json
import re
import unittest

from scripts import reference_pages as reference
from scripts.validate import ROOT


class ReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.categories, cls.known = reference.load()
        cls.catalog = json.loads((ROOT / reference.CATALOG).read_text(encoding="utf-8"))["entries"]

    def test_catalog_has_the_approved_inventory(self):
        self.assertEqual(len(self.catalog), 100)
        self.assertEqual([len(entries) for entries in self.categories.values()], [10, 10, 8, 8, 8, 8, 9, 9, 6, 8, 8, 8])
        self.assertEqual([e["id"] for e in self.catalog], [e["id"] for g in self.categories.values() for e in g])

    def test_pages_match_the_catalog(self):
        self.assertEqual(len(reference.pages()), 36)
        self.assertEqual(reference.outdated(), [])

    def test_code_is_identical_in_all_locales(self):
        for category in self.categories:
            shown = [re.findall(r"(?ms)^```.*?^```$", reference.render(category, locale, self.categories, self.known))
                     for locale in reference.LOCALES]
            self.assertEqual(len(shown[0]), 2 * len(self.categories[category]))
            self.assertEqual(shown, [shown[0]] * 3)

    def test_python_examples_check_a_result(self):
        for entry in self.catalog:
            if not entry["id"].startswith(reference.COMMANDS + "."):
                with self.subTest(entry=entry["id"]):
                    tree = ast.parse("\n".join(entry["example"]))
                    self.assertTrue(any(isinstance(node, ast.Assert) for node in ast.walk(tree)) or
                                    "pytest.raises" in "\n".join(entry["example"]))

    def test_invalid_catalogs_are_rejected(self):
        def change(function):
            catalog = copy.deepcopy(self.catalog)
            function(catalog)
            return catalog

        cases = {
            "missing entry": lambda c: c.pop(),
            "duplicate ID": lambda c: c[1].update(id=c[0]["id"]),
            "unknown category": lambda c: c[0].update(id="other.path"),
            "missing locale": lambda c: c[0]["purpose"].pop("es"),
            "empty text": lambda c: c[0]["purpose"].update(es=" "),
            "unknown lesson": lambda c: c[0].update(lesson="m01.unknown"),
            "not a lesson": lambda c: c[0].update(lesson="m10.inventory-crud-api"),
            "extra field": lambda c: c[0].update(note="x"),
            "empty example": lambda c: c[0].update(example=[]),
            "fence in the example": lambda c: c[0].update(example=["```"]),
            "duplicate name": lambda c: c[1].update(name=c[0]["name"]),
        }
        self.assertTrue(reference.check(self.catalog, self.known))
        for name, function in cases.items():
            with self.subTest(case=name), self.assertRaises(ValueError):
                reference.check(change(function), self.known)


if __name__ == "__main__":
    unittest.main()
