"""Published M00 examples must match the files and cases that the smoke runs."""
import json
import re
import unittest

from scripts import m00_smoke as smoke
from scripts.validate import ROOT

FENCE = re.compile(r"^```([a-z]+)\n(.*?)\n```$", re.MULTILINE | re.DOTALL)
SUFFIXES = ("", ".pt-BR", ".es")
SOLUTION = ROOT / smoke.STEPS / "solution"
# lesson slug -> solution files shown in full
SOURCES = {"asgi-and-uvicorn": ("asgi_hello.py",), "first-application": ("main.py",),
           "reload-and-debugging": ("buggy.py",), "calling-your-api": ("call_service.py",)}


class M00LessonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        manifest = json.loads((ROOT / "curriculum/manifest.json").read_text(encoding="utf-8"))
        cls.slugs = [entry["id"].split(".", 1)[1] for entry in manifest["modules"][0]["entries"]]
        cls.lessons = {(slug, suffix): (ROOT / "modules/m00" / slug / ("README" + suffix + ".md")).read_text(encoding="utf-8")
                       for slug in cls.slugs for suffix in SUFFIXES}

    def commands(self, slug, suffix, prefix):
        lines = []
        for language, body in FENCE.findall(self.lessons[slug, suffix]):
            if language in ("bash", "powershell"):
                lines.extend(line for line in body.splitlines() if line.startswith(prefix))
        return lines

    def test_curl_commands_are_exactly_the_smoke_cases(self):
        self.assertLessEqual(set(smoke.CASES), set(self.slugs))
        for (slug, suffix) in self.lessons:
            with self.subTest(slug=slug, suffix=suffix):
                published = {re.sub(r"^curl\.exe", "curl", c) for c in self.commands(slug, suffix, "curl")}
                expected = {case[0] for _, requests in smoke.CASES.get(slug, ()) for case in requests}
                self.assertEqual(published, expected)

    def test_server_commands_are_smoke_cases(self):
        reload_command = smoke.START + " --reload --reload-dir " + smoke.STEPS + "/start"
        client = "python " + smoke.STEPS + "/solution/call_service.py"
        for (slug, suffix) in self.lessons:
            with self.subTest(slug=slug, suffix=suffix):
                published = {c for c in self.commands(slug, suffix, "python ")
                             if smoke.STEPS in c or "inventory-service" in c}
                expected = {command for command, _ in smoke.CASES.get(slug, ())}
                if slug == "reload-and-debugging":
                    expected.add(reload_command)
                if slug == "calling-your-api":
                    expected.add(client)
                self.assertEqual(published, expected)

    def test_shown_code_matches_solution_files(self):
        for slug, names in SOURCES.items():
            for suffix in SUFFIXES:
                blocks = [body for language, body in FENCE.findall(self.lessons[slug, suffix]) if language == "python"]
                expected = [(SOLUTION / name).read_text(encoding="utf-8").rstrip("\n") for name in names]
                with self.subTest(slug=slug, suffix=suffix):
                    self.assertEqual(blocks, expected)

    def test_expected_bodies_are_shown(self):
        for slug, servers in smoke.CASES.items():
            for _, requests in servers:
                for command, _, _, body in requests:
                    for suffix in SUFFIXES:
                        if body is not None:
                            with self.subTest(command=command, slug=slug, suffix=suffix):
                                self.assertIn(body, self.lessons[slug, suffix])
        for suffix in SUFFIXES:
            self.assertIn(smoke.CLIENT_OUTPUT, self.lessons["calling-your-api", suffix])

    def test_code_fences_are_identical_in_all_locales(self):
        for slug in self.slugs:
            english = FENCE.findall(self.lessons[slug, ""])
            self.assertTrue(english)
            for suffix in SUFFIXES[1:]:
                with self.subTest(slug=slug, suffix=suffix):
                    self.assertEqual(FENCE.findall(self.lessons[slug, suffix]), english)

    def test_servers_stay_on_loopback(self):
        for (slug, suffix), content in self.lessons.items():
            for _, body in FENCE.findall(content):
                with self.subTest(slug=slug, suffix=suffix):
                    self.assertNotIn("0.0.0.0", body)
                    for line in body.splitlines():
                        if "-m uvicorn" in line:
                            self.assertIn("--host 127.0.0.1", line)

    def test_start_has_no_route_and_solution_does(self):
        start = (ROOT / smoke.STEPS / "start" / "main.py").read_text(encoding="utf-8")
        self.assertNotIn("@app.", start)
        self.assertIn('@app.get("/health")', (SOLUTION / "main.py").read_text(encoding="utf-8"))

    def test_command_parsers_fail_closed(self):
        self.assertEqual(smoke.parse_curl("curl.exe -I http://127.0.0.1:8000/docs"), ("HEAD", "/docs"))
        for command in ("curl https://example.com/", "curl -X POST http://127.0.0.1:8000/health", "wget x"):
            with self.subTest(command=command), self.assertRaises(ValueError):
                smoke.parse_curl(command)
        self.assertEqual(smoke.server_arguments(smoke.SERVICE)[-2:], ["--port", "0"])
        for command in ("bash run.sh --port 8000", "python main.py --port 9000"):
            with self.subTest(command=command), self.assertRaises(ValueError):
                smoke.server_arguments(command)

    def test_compare_reports_each_difference(self):
        expected = (200, smoke.JSON, smoke.HEALTH)
        self.assertEqual(smoke.compare("x", expected, expected), [])
        self.assertEqual(len(smoke.compare("x", expected, (404, smoke.TEXT, "no"))), 3)
        self.assertEqual(smoke.compare("x", (200, smoke.HTML, None), (200, smoke.HTML, "any")), [])


if __name__ == "__main__":
    unittest.main()
