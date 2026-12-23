"""The release notes state the numbers of the published curriculum."""
import json
import re
import unittest

from scripts import presentation

NOTES = {locale: f"docs/releases/v1.1.0{suffix}.md" for locale, suffix in presentation.SUFFIX.items()}
ROW = re.compile(r"(?m)^\| [^|]+ \| (\d+) \|$")


class ReleaseTests(unittest.TestCase):
    def test_numbers_match_the_manifest_and_the_catalogs(self):
        root = presentation.ROOT
        manifest = presentation.load(root, "curriculum/manifest.json")
        entries = [e for module in manifest["modules"] for e in module["entries"] if e["status"] == "published"]
        kinds = [entry["localizedPaths"]["en"].split("/")[0] for entry in entries]
        records = [len(presentation.load(root, path)[key]) for path, key in presentation.RECORDS]
        files = {path for entry in entries for path in entry["localizedPaths"].values()}
        reference = len(presentation.load(root, "reference/catalog.json")["entries"])
        assessments = sum(kinds.count(kind) for kind in ("quizzes", "challenges", "interviews"))
        expected = [len(manifest["modules"]), len(entries), kinds.count("modules"), kinds.count("projects"),
                    kinds.count("reference"), reference, assessments, len(files), sum(records), *records]
        for locale, name in NOTES.items():
            with self.subTest(locale=locale):
                text = (root / name).read_text(encoding="utf-8")
                self.assertEqual([int(value) for value in ROW.findall(text)], expected)

    def test_readmes_link_the_notes(self):
        for locale, name in presentation.READMES.items():
            text = (presentation.ROOT / name).read_text(encoding="utf-8")
            self.assertEqual(text.count(f"]({presentation.relative(locale, NOTES[locale])})"), 1, name)


if __name__ == "__main__":
    unittest.main()
