import unittest

from scripts import curriculum_qa as qa


def trio(en, pt=None, es=None, path="modules/m00/sample/README.md"):
    group = {"en": path, "pt-BR": path[:-3] + ".pt-BR.md", "es": path[:-3] + ".es.md"}
    return qa.parity_errors(group, {"en": en, "pt-BR": en if pt is None else pt, "es": en if es is None else es})


BASE = "# Title\n\nSee `curl -i`.\n\n```bash\ncurl -i http://127.0.0.1:8080/health\n```\n\n```text\nStep   Status\n```\n"


class CurriculumQaTests(unittest.TestCase):
    def test_repository_passes(self):
        errors, counts = qa.check()
        self.assertEqual(errors, [])
        self.assertGreaterEqual(counts["trios"], 150)
        self.assertEqual(counts["curriculum"], 106)
        self.assertEqual(counts["documents"], 3 * counts["trios"] + 1)  # plus the English PR template

    def test_identical_trio_and_translated_text_blocks_pass(self):
        self.assertEqual(trio(BASE), [])
        self.assertEqual(trio(BASE, pt=BASE.replace("Step ", "Passo"), es=BASE.replace("Step   Status", "Paso   Estado")), [])

    def test_structure_must_match(self):
        self.assertIn("line counts differ", trio(BASE, pt=BASE + "\n")[0])
        self.assertIn("heading structure", trio(BASE, es=BASE.replace("# Title", "## Title"))[0])
        self.assertIn("code block counts", trio(BASE, pt=BASE.replace("```text\nStep   Status\n```", "Step\nStatus\nDone"))[0])
        self.assertIn("info strings", trio(BASE, pt=BASE.replace("```bash", "```sh"))[0])
        self.assertIn("unclosed", trio(BASE[:-4] + "\n\n")[0])

    def test_tab_and_empty_atx_headings_are_compared(self):
        for en, pt in (("#\tExtra", "##\tExtra"), ("#", "##"), ("### Extra", "###\tExtra ##")):
            with self.subTest(en=en, pt=pt):
                doc = BASE + en + "\n"
                errors = trio(doc, pt=BASE + pt + "\n")
                same = en.split()[0].split("\t")[0] == pt.split()[0].split("\t")[0]
                self.assertEqual(errors, [] if same else ["modules/m00/sample/README.md: heading structure differs"])

    def test_urls_are_the_same_in_every_language(self):
        doc = BASE + "\n```text\nOpen http://127.0.0.1:8080/lab/cache/catalog in a browser.\n```\n"
        moved = doc.replace("Open http://127.0.0.1:8080/lab/cache/catalog in a browser.", "Abra http://127.0.0.1:8081/lab/cache/catalog.")
        self.assertEqual(trio(doc, pt=moved), ["modules/m00/sample/README.md: URLs differ in pt-BR: http://127.0.0.1:8080/lab/cache/catalog, http://127.0.0.1:8081/lab/cache/catalog"])
        self.assertEqual(trio(doc, pt=doc.replace("Open", "Abra"), es=doc.replace("Open", "Abre")), [])

    def test_carriage_returns_are_refused(self):
        errors = qa.subset_errors("a.md", "# Title\r\n\nText\r\n#\r\n")
        self.assertEqual(len(errors), 3)
        self.assertIn("a.md:1: unsupported Markdown: carriage return", errors[0])

    def test_commands_and_inline_code_must_not_be_translated(self):
        changed = BASE.replace("curl -i http", "curl -I http")
        self.assertIn("code block 1 (bash) differs", trio(BASE, es=changed)[0])
        renamed = BASE.replace("`curl -i`", "`curl -v`")
        self.assertIn("inline code differs in pt-BR", trio(BASE, pt=renamed)[0])
        # Specifications may translate placeholders inside inline code.
        self.assertEqual(trio(BASE, pt=renamed, path="docs/specs/sample/README.md"), [])

    def test_indented_fences_and_code_are_compared(self):
        # One to three spaces before a fence are valid Markdown; deeper code is compared too.
        for indent in (" ", "  ", "   "):
            with self.subTest(indent=repr(indent)):
                doc = BASE + "\n%s```bash\n%scurl -i http://127.0.0.1:8080/health\n%s```\n" % (indent, indent, indent)
                errors = trio(doc, pt=doc.replace("curl -i http://127.0.0.1:8080/health\n" + indent + "```",
                                                  "curl -I http://127.0.0.1:8080/health\n" + indent + "```"))
                self.assertEqual(len(errors), 1, errors)
                self.assertIn("code block 3 (bash) differs", errors[0])
        indented = BASE + "\n    curl -i http://127.0.0.1:8080/products\n"
        changed = indented.replace("-i http://127.0.0.1:8080/products", "-I http://127.0.0.1:8080/products")
        self.assertEqual(trio(indented, es=changed), ["modules/m00/sample/README.md: indented code differs between languages (block 3)"])
        self.assertEqual(trio(indented), [])
        for prefix in ("     ", "        ", "\t", "  \t", "\t  "):
            with self.subTest(prefix=repr(prefix)):
                deep = BASE + "\n%scurl -i http://127.0.0.1:8080/products\n" % prefix
                errors = trio(deep, pt=deep.replace("-i http://127.0.0.1:8080/products", "-I http://127.0.0.1:8080/products"))
                self.assertEqual(errors, ["modules/m00/sample/README.md: indented code differs between languages (block 3)"])
        # A tilde fence may carry backticks in its info string and is still compared.
        tilde = BASE + "\n~~~bash `x`\ncurl -i http://127.0.0.1:8080/products\n~~~\n"
        errors = trio(tilde, es=tilde.replace("-i http://127.0.0.1:8080/products", "-I http://127.0.0.1:8080/products"))
        self.assertEqual(errors, ["modules/m00/sample/README.md: code block 3 (bash `x`) differs between languages"])

    def test_fences_inside_quotes_and_lists_are_compared(self):
        for prefix in ("> ", ">", "> > ", "- ", "1. ", "  > "):
            with self.subTest(prefix=prefix):
                doc = BASE + "\n%s```bash\n%scurl -i http://127.0.0.1:8080/products\n%s```\n" % (prefix, prefix, prefix)
                errors = trio(doc, pt=doc.replace("-i http://127.0.0.1:8080/products", "-I http://127.0.0.1:8080/products"))
                self.assertEqual(errors, ["modules/m00/sample/README.md: code block 3 (bash) differs between languages"])

        quoted = BASE + "\n>     curl -i http://127.0.0.1:8080/products\n"
        errors = trio(quoted, es=quoted.replace("-i http://127.0.0.1:8080/products", "-I http://127.0.0.1:8080/products"))
        self.assertEqual(errors, ["modules/m00/sample/README.md: indented code differs between languages (block 3)"])

    def test_markdown_outside_the_subset_is_refused(self):
        refused = {"<pre>curl -i</pre>": "raw HTML", "<code>curl</code>": "raw HTML", "a <b>bold</b> word": "raw HTML",
                   "<!-- hidden -->": "raw HTML", "<PRE class='x'>": "raw HTML",
                   "  # Added heading": "column 0", "   ## Added": "column 0", "> ## Quoted": "column 0", "- # Listed": "column 0",
                   "======": "Setext", "------": "Setext", "-": "Setext", "> ===": "Setext", "***": "Setext", "_ _ _": "Setext",
                   "a two-line `curl -i": "inline code", "``curl -i``": "inline code", "a `` ` `` span": "inline code"}
        for line, reason in refused.items():
            with self.subTest(line=line):
                errors = qa.subset_errors("a.md", "# Title\n\nText.\n" + line + "\n")
                self.assertEqual(len(errors), 1, errors)
                self.assertTrue(errors[0].startswith("a.md:4: unsupported Markdown"), errors[0])
                self.assertIn(reason, errors[0])
        allowed = ("# Title", "## Section", "- item with `code` and #hashtag", "| a | b |", "| --- | --- |",
                   "Quoted `<pre>` is a mention.", "1. step", "> plain quote", "Text with a - dash")
        self.assertEqual(qa.subset_errors("a.md", "\n".join(allowed) + "\n```bash\n<pre>\n## x\n===\n```\n"), [])
        # check() applies it to every tracked document.
        target = "modules/m00/what-is-fastapi/README.md"
        real = lambda path: (qa.ROOT / path).read_text(encoding="utf-8")
        errors, _ = qa.check(read=lambda path: real(path) + ("<pre>curl</pre>\n" if path == target else ""))
        self.assertIn(target + ":%d: unsupported Markdown: raw HTML; use Markdown" % (real(target).count("\n") + 1), errors)

    def test_each_check_reaches_the_tracked_documents(self):
        target = "modules/m00/what-is-fastapi/README.md"
        for added, reason in (("https://www.google.com/", "outside the guide policy"), ("TODO", "unfinished text marker"),
                              ("One more line.", "line counts differ")):
            def read(path, added=added):
                return (qa.ROOT / path).read_text(encoding="utf-8") + (added + "\n" if path == target else "")
            with self.subTest(added=added):
                errors, _ = qa.check(read=read)
                self.assertTrue([e for e in errors if e.startswith(target) and reason in e], errors)

    def test_url_schemes_are_case_insensitive(self):
        for url in ("HTTPS://api.github.com/user", "Http://www.google.com/", "hTTp://API.EXAMPLE.COM/"):
            with self.subTest(url=url):
                self.assertEqual(len(qa.url_errors("a.md", "curl " + url)), 1)
        self.assertEqual(qa.url_errors("a.md", "HTTP://127.0.0.1:8080/health HTTPS://API.EXAMPLE.COM/"), [])

    def test_url_policy(self):
        ok = ("http://127.0.0.1:8080/health http://localhost:3000 https://api.example.com/v1 "
              "https://json-schema.org/draft/2020-12/schema http://user:password@host/ https://docs.example.org.invalid/ "
              "http://shop.example sqlite:///practice.db sqlite:// https://github.com/RamonRDR/fastapi-study-guide.git")
        self.assertEqual(qa.url_errors("a.md", ok), [])
        for bad, reason in (("https://www.google.com/", "outside the guide policy"),
                            ("http://api.example.com/", "without https"),
                            ("http://json-schema.org/", "without https"),
                            ("https://github.com/RamonRDR/other.git", "outside the guide policy"),
                            ("https://github.com/RamonRDR/fastapi-study-guide", "outside the guide policy"),
                            ("sqlite:////var/lib/real.db", "scheme"),
                            ("sqlite:///../real.db", "scheme"),
                            ("postgresql://user@db.example.com/shop", "scheme"),
                            ("ftp://127.0.0.1/file", "scheme"),
                            ("https://127.0.0.1.attacker.net/", "outside the guide policy")):
            with self.subTest(bad=bad):
                errors = qa.url_errors("a.md", "see " + bad)
                self.assertEqual(len(errors), 1)
                self.assertIn(reason, errors[0])

    def test_register_links_are_narrow(self):
        base = "https://github.com/RamonRDR/"
        page = qa.RELATED + ".es.md"
        good = base + "sql-study-guide/blob/v1.0.0/modules/m07/transactions/README.es.md"
        self.assertEqual(qa.url_errors(page, good), [])
        self.assertEqual(qa.url_errors(page, base + "python-study-guide/blob/v2.0.0/functions/05-type-hints/README.es.md"), [])
        contract = base + "software-testing-study-guide/blob/v1.0.0/docs/adr/0007-integration-contract.es.md"
        self.assertEqual(qa.url_errors(page, contract), [])
        for path, url in (("README.md", good), (qa.RELATED + ".md", good), (page, good.replace(".es.md", ".md")),
                          (page, good.replace("v1.0.0", "main")), (page, good.replace("v1.0.0", "v2.0.0")),
                          (page, good.replace("sql-study-guide", "other")), (page, good.replace("RamonRDR", "someone")),
                          (page, good.replace("modules", "..")), (page, good + "?raw=1"),
                          (page, contract.replace("0007-", "0008-"))):
            with self.subTest(path=path, url=url):
                self.assertEqual(len(qa.url_errors(path, url)), 1)
        # A different destination in one language is still a difference.
        def read(path):
            text = (qa.ROOT / path).read_text(encoding="utf-8")
            return text.replace("/blob/v2.0.0/", "/blob/v2.0.0/other/", 1) if path == page else text
        errors, _ = qa.check(read=read)
        self.assertEqual(len(errors), 1)
        self.assertIn("URLs differ in es", errors[0])

    def test_placeholder_markers_are_case_sensitive(self):
        self.assertTrue(qa.PLACEHOLDER.search("TODO: write this"))
        self.assertTrue(qa.PLACEHOLDER.search("Fill XXX here"))
        self.assertIsNone(qa.PLACEHOLDER.search("the product XXX-999 does not exist"))
        self.assertTrue(qa.PLACEHOLDER.search("Lorem ipsum dolor"))
        self.assertIsNone(qa.PLACEHOLDER.search("todo o corpo e todos os campos"))
        self.assertIsNone(qa.PLACEHOLDER.search(qa.INLINE.sub("", "markers such as `TODO` are mentioned")))

    def test_every_document_needs_its_translations(self):
        groups, errors = qa.trios(["guide/README.md", "guide/README.pt-BR.md", "other/README.es.md",
                                   "README.md", "docs/localized/README.pt-BR.md", "docs/localized/README.es.md"])
        self.assertIn("missing es translation of guide/README.md", errors)
        self.assertIn("translation without English source: other/README.es.md", errors)
        self.assertEqual(groups["README.md"]["es"], "docs/localized/README.es.md")
        self.assertEqual(len(errors), 2)


if __name__ == "__main__":
    unittest.main()
