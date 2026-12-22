import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts import curriculum_qa, presentation


class PresentationTests(unittest.TestCase):
    def setUp(self):
        self.root = presentation.ROOT
        self.readmes = {
            locale: (self.root / path).read_text(encoding="utf-8")
            for locale, path in presentation.READMES.items()
        }

    def test_published_readmes(self):
        for locale, text in self.readmes.items():
            with self.subTest(locale=locale):
                self.assertEqual(presentation.check_readme(self.root, locale, text), [])

    def test_changed_nav_destination_and_duplicate_badge_detected(self):
        english = self.readmes["en"]
        wrong = english.replace("git-study-guide/blob/main/README.md", "git-study-guide/blob/main/CHANGELOG.md")
        self.assertIn("README.md: presentation header differs", presentation.check_readme(self.root, "en", wrong))
        duplicate = english + "\n![Duplicate](docs/assets/learning-hub/study-fastapi-en.svg)\n"
        self.assertEqual(
            presentation.check_readme(self.root, "en", duplicate),
            ["README.md: current guide badge must appear once"],
        )

    def test_table_rejects_wrong_titles_first_entries_and_counts(self):
        source = self.readmes["en"]
        for from_text, to_text in (
            ("Path Operations &amp; Routing", "Routing"),
            ("<a href=\"modules/m01/path-operations/README.md", "<a href=\"modules/m01/status-codes/README.md"),
            ("Published entries: 106", "Published entries: 105"),
        ):
            with self.subTest(to_text=to_text):
                self.assertEqual(
                    presentation.check_readme(self.root, "en", source.replace(from_text, to_text)),
                    ["README.md: roadmap titles, links or counts differ"],
                )

    def test_repeated_presentation_address_detected(self):
        repeated = self.readmes["en"] + "\n[Hub](https://github.com/RamonRDR/learning-hub/blob/main/README.md)\n"
        self.assertEqual(
            presentation.check_readme(self.root, "en", repeated),
            ["README.md: presentation URL count differs for https://github.com/RamonRDR/learning-hub/blob/main/README.md"],
        )

    def test_unlinked_image_path_still_checked(self):
        source = self.readmes["pt-BR"] + "\n![Imagem](missing.png)\n"
        self.assertEqual(
            presentation.check_readme(self.root, "pt-BR", source),
            ["docs/localized/README.pt-BR.md: invalid local presentation reference missing.png"],
        )

    def test_external_policy_is_exact_and_scoped(self):
        link = "https://github.com/RamonRDR/learning-hub/blob/main/README.md"
        self.assertEqual(curriculum_qa.url_errors("README.md", link), [])
        for file, url in (
            ("README.md", link.replace("/main/", "/draft/")),
            ("docs/localized/README.pt-BR.md", link),
            ("modules/m00/example/README.md", link),
        ):
            with self.subTest(file=file, url=url):
                self.assertEqual(curriculum_qa.url_errors(file, url), [f"{file}: URL outside the guide policy {url}"])

    def test_locale_navigation_does_not_exempt_other_urls_from_parity(self):
        self.assertEqual(curriculum_qa.parity_errors(presentation.READMES, self.readmes), [])
        english = self.readmes["en"].replace(
            "Created and maintained by Ramon Rodriguez",
            "Created and maintained by Ramon Rodriguez https://example.com",
        )
        errors = curriculum_qa.parity_errors(presentation.READMES, {**self.readmes, "en": english})
        self.assertEqual(len(errors), 2)
        self.assertTrue(all("URLs differ" in error and "https://example.com" in error for error in errors))

    def test_presentation_follows_the_readme_standard_in_every_locale(self):
        for locale, text in self.readmes.items():
            with self.subTest(locale=locale):
                lines = text.splitlines()
                self.assertEqual(lines[4:8], ['<div align="center">', "", f"### {presentation.LABELS[locale]['slogan']}", ""])
                close = lines.index("</div>")
                self.assertEqual(lines[close - 1], "")
                for marker in ("<!-- learning-hub:start -->", "<!-- learning-hub:end -->", "<hr />",
                               "<!-- technical-badges:start -->", "<!-- technical-badges:end -->"):
                    self.assertTrue(4 < lines.index(marker) < close, marker)
                self.assertEqual(lines.count("<hr />"), 5)
                self.assertTrue(all(4 < i < close for i, line in enumerate(lines) if "<img" in line))
                self.assertEqual(text.count('<table align="center">'), 1)
                self.assertGreater(text.index('<table align="center">'), text.index("</div>"))
                self.assertEqual(curriculum_qa.subset_errors(presentation.READMES[locale], text), [])
                without_wrapper = text.replace('<div align="center">\n\n', "").replace("\n\n</div>", "")
                self.assertIn(
                    f"{presentation.READMES[locale]}: presentation header differs",
                    presentation.check_readme(self.root, locale, without_wrapper),
                )

    def test_html_exception_is_limited_to_the_exact_generated_blocks(self):
        text = self.readmes["en"]
        html = [line for line in text.splitlines() if curriculum_qa.RAW_HTML.search(curriculum_qa.INLINE.sub("", line))]
        self.assertGreater(len(html), 20)
        cases = (
            ("modules/m00/example/README.md", text, len(html)),
            ("README.md", text + '\n<div align="center">\n\nExtra\n\n</div>\n', 2),
            ("README.md", text.replace("\n## How to study", "\n<script>alert(1)</script>\n## How to study", 1), 1),
        )
        for path, candidate, count in cases:
            with self.subTest(path=path, count=count):
                errors = curriculum_qa.subset_errors(path, candidate)
                self.assertEqual(len(errors), count)
                self.assertTrue(all("raw HTML" in error for error in errors))
        header_lines = presentation.header("en").count("\n") + 1
        changed_header = text.replace('width="100%"', 'width="90%"', 1)
        self.assertGreater(len(curriculum_qa.subset_errors("README.md", changed_header)), header_lines // 2)
        changed_table = text.replace('<td align="right">8</td>', '<td align="right">9</td>', 1)
        table_errors = curriculum_qa.subset_errors("README.md", changed_table)
        table_lines = [line for line in presentation.curriculum(self.root, "en").splitlines() if line.lstrip().startswith("<")]
        self.assertEqual(len(table_lines), 18)
        self.assertEqual(len(table_errors), len(table_lines))

    def test_index_lists_every_entry_once_and_refuses_changes(self):
        folder = Path(tempfile.mkdtemp(prefix="presentation-"))
        self.addCleanup(shutil.rmtree, folder, True)
        shutil.copytree(self.root / "curriculum", folder / "curriculum")
        (folder / "docs").mkdir()
        modules = json.loads((self.root / "curriculum/manifest.json").read_text(encoding="utf-8"))["modules"]
        for locale, name in presentation.INDEXES.items():
            with self.subTest(locale=locale):
                self.assertEqual(presentation.check_index(self.root, locale), [])
                self.assertEqual(presentation.check_index(folder, locale), [f"{name}: differs from the manifest"])
                text = presentation.index(folder, locale)
                for module in modules:
                    for entry in module["entries"]:
                        self.assertEqual(text.count(f"](../{entry['localizedPaths'][locale]})"), 1, entry["id"])
                (folder / name).write_text(text, encoding="utf-8", newline="\n")
                self.assertEqual(presentation.check_index(folder, locale), [])
                (folder / name).write_text(text + "extra\n", encoding="utf-8", newline="\n")
                self.assertEqual(presentation.check_index(folder, locale), [f"{name}: differs from the manifest"])

    def test_write_restores_the_generated_parts_and_keeps_the_text(self):
        folder = Path(tempfile.mkdtemp(prefix="presentation-"))
        self.addCleanup(shutil.rmtree, folder, True)
        for path in ("curriculum", "quizzes", "challenges", "interviews"):
            shutil.copytree(self.root / path, folder / path)
        (folder / "docs/localized").mkdir(parents=True)
        for locale, name in presentation.READMES.items():
            changed = self.readmes[locale].replace('width="100%"', 'width="90%"').replace("M07</td>", "M77</td>")
            (folder / name).write_text(changed, encoding="utf-8", newline="\n")
        presentation.write(folder)
        for locale, name in presentation.READMES.items():
            self.assertEqual((folder / name).read_text(encoding="utf-8"), self.readmes[locale])
            self.assertEqual(presentation.check_index(folder, locale), [])

    def test_versions_come_from_the_lock(self):
        lock = (self.root / "requirements/runtime.txt").read_text(encoding="utf-8")
        for package in ("fastapi", "pydantic", "sqlalchemy"):
            self.assertIn(f"\n{package}=={presentation.version(package)} ", "\n" + lock)
            self.assertIn(presentation.version(package), self.readmes["es"])



if __name__ == "__main__":
    unittest.main()
