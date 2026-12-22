"""Lessons from M01 on must show exactly the files and cases that the smoke runs."""
import ast
import json
import re
import unittest

from scripts import lesson_smoke as smoke
from scripts.validate import ROOT

FENCE = re.compile(r"^```([a-z]+)\n(.*?)\n```$", re.MULTILINE | re.DOTALL)
SUFFIXES = ("", ".pt-BR", ".es")


def shown_response(case):
    lines = [(str(case["status"]) + " " + case["type"]).strip()]
    lines += [name + ": " + value for name, value in case.get("headers", {}).items()]
    if case["body"]:
        lines.append(case["body"].replace("\r\n", "\n").rstrip("\n"))
    return "\n".join(lines)


class ModuleLessonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        manifest = json.loads((ROOT / "curriculum/manifest.json").read_text(encoding="utf-8"))
        cls.published = {m["id"].lower(): [e["id"].split(".", 1)[1] for e in m["entries"]]
                         for m in manifest["modules"][1:10]
                         if all(e["status"] == "published" for e in m["entries"])}
        cls.cases = {module: smoke.load_cases(module) for module in smoke.modules()}
        cls.fences = {(module, slug, suffix): FENCE.findall(
            (ROOT / "modules" / module / slug / ("README" + suffix + ".md")).read_text(encoding="utf-8"))
            for module, slugs in cls.published.items() for slug in slugs for suffix in SUFFIXES}

    def groups(self, module, slug):
        return self.cases[module].get(slug, [])

    def test_every_published_module_and_lesson_has_cases(self):
        self.assertEqual(set(self.cases), set(self.published))
        for module, slugs in self.published.items():
            self.assertEqual(list(self.cases[module]), slugs)

    def test_curl_commands_are_exactly_the_cases(self):
        for (module, slug, suffix), fences in self.fences.items():
            shown = [line for language, body in fences if language == "bash"
                     for line in body.splitlines() if line.startswith("curl")]
            expected = [case["curl"] for group in self.groups(module, slug) for case in group.get("requests", [])]
            with self.subTest(module=module, slug=slug, suffix=suffix):
                self.assertEqual(sorted(shown), sorted(expected))

    def test_server_commands_are_checked(self):
        for (module, slug, suffix), fences in self.fences.items():
            shown = {line for language, body in fences if language == "bash"
                     for line in body.splitlines() if "uvicorn" in line}
            checked = {g["server"] for groups in self.cases[module].values() for g in groups if "server" in g}
            # A learner may create a package in start/ that has the same layout as the checked solution.
            checked |= {command.replace("/solution ", "/start ") for command in checked if "/solution " in command}
            with self.subTest(module=module, slug=slug, suffix=suffix):
                self.assertLessEqual({g["server"] for g in self.groups(module, slug) if "server" in g}, shown)
                self.assertLessEqual(shown, checked)
                if checked:
                    self.assertTrue(any("/start " in command for command in shown))

    def test_fixed_commands_and_outputs_are_the_cases(self):
        for (module, slug, suffix), fences in self.fences.items():
            shown = [line for language, body in fences if language == "bash"
                     for line in body.splitlines() if re.search("alembic|pytest", line)]
            text = [body for language, body in fences if language == "text"]
            steps = [step for group in self.groups(module, slug) for step in group.get("commands", [])]
            tests = {step["run"] for groups in self.cases[module].values() for group in groups
                     for step in group.get("commands", []) if step["run"].endswith("/start")}
            with self.subTest(module=module, slug=slug, suffix=suffix):
                # Commands on start/ change the learner's own files, so the smoke does not run them.
                self.assertEqual([line for line in shown if "/start" not in line],
                                 [step["run"] for step in steps if step["run"] not in tests])
                self.assertEqual({line for line in shown if line.endswith("/start")}, tests)
                for step in steps:
                    if step["run"] in tests:
                        continue
                    self.assertTrue(not step["output"] or any(step["output"] in body for body in text), step["run"])

    def test_responses_are_shown(self):
        for (module, slug, suffix), fences in self.fences.items():
            text = "\n\n".join(body for language, body in fences if language == "text")
            for group in self.groups(module, slug):
                if "server" not in group or "/start " in group["server"]:
                    continue
                expected = "\n\n".join(shown_response(case) for case in group["requests"])
                with self.subTest(module=module, slug=slug, suffix=suffix, server=group["server"]):
                    self.assertIn(expected, text)

    def test_shown_files_match_the_repository(self):
        for (module, slug, suffix), fences in self.fences.items():
            folder = ROOT / smoke.STEPS / module
            sources = {"python": [p.read_text(encoding="utf-8").strip("\n")
                                  for name in ("examples", "solution") for p in folder.glob(name + "/**/*.py")],
                       "json": [p.read_text(encoding="utf-8").strip("\n")
                                for name in ("requests", "examples") for p in folder.glob(name + "/*.json")],
                       "ini": [p.read_text(encoding="utf-8").strip("\n") for p in folder.glob("**/*.ini")]}
            for language, body in fences:
                if language in sources:
                    with self.subTest(module=module, slug=slug, suffix=suffix, body=body[:40]):
                        self.assertIn(body, sources[language])

    def test_fences_are_identical_in_all_locales(self):
        for module, slugs in self.published.items():
            for slug in slugs:
                for suffix in SUFFIXES[1:]:
                    with self.subTest(module=module, slug=slug, suffix=suffix):
                        self.assertEqual(self.fences[module, slug, suffix], self.fences[module, slug, ""])

    def test_step_files_parse_and_are_all_used(self):
        for module in self.published:
            folder = ROOT / smoke.STEPS / module
            for source in folder.glob("**/*.py"):
                with self.subTest(source=source.name):
                    ast.parse(source.read_text(encoding="utf-8"))
            commands = json.dumps(self.cases[module])
            for request in folder.glob("requests/*"):
                self.assertIn("/requests/" + request.name, commands)


class LessonSmokeParserTests(unittest.TestCase):
    ENTRY = "inventory-service/steps/m01/requests/entry.json"

    def test_supported_options(self):
        method, path, headers, data = smoke.parse_curl(
            'curl -i -X POST "http://127.0.0.1:8000/x?a=1&b=2" -H "Content-Type: application/json" -d "@' +
            self.ENTRY + '"', "m01")
        self.assertEqual((method, path, headers), ("POST", "/x?a=1&b=2", [("Content-Type", "application/json")]))
        self.assertEqual(json.loads(data), {"sku": "CBL-001", "quantity": 25})
        self.assertEqual(smoke.parse_curl('curl -b "a=1" http://127.0.0.1:8000/', "m01")[2], [("Cookie", "a=1")])

    def test_unsupported_commands_fail_closed(self):
        for command in ("wget http://127.0.0.1:8000/", "curl https://example.com/", "curl -X TRACE http://127.0.0.1:8000/",
                        "curl -k http://127.0.0.1:8000/", "curl http://127.0.0.1:8000/a http://127.0.0.1:8000/b",
                        "curl -d a=1 http://127.0.0.1:8000/", 'curl -d "@LICENSE" http://127.0.0.1:8000/',
                        'curl -d "@' + self.ENTRY + '" http://127.0.0.1:8000/', "curl -H broken http://127.0.0.1:8000/",
                        "curl -X", "curl -i", 'curl -H "@LICENSE" http://127.0.0.1:8000/',
                        'curl -H "@' + self.ENTRY + '" http://127.0.0.1:8000/'):
            with self.subTest(command=command), self.assertRaises(ValueError):
                smoke.parse_curl(command, "m01")

    def test_server_commands_stay_on_loopback(self):
        good = ("python -m uvicorn main:app --app-dir inventory-service/steps/m01/start"
                " --host 127.0.0.1 --port 8000")
        smoke.check_server("m01", good)
        for bad in (good.replace("127.0.0.1", "0.0.0.0"), good.replace("m01", "m02"), good + " --reload",
                    good.replace("start", "../start"), good.replace("uvicorn", "http.server")):
            with self.subTest(command=bad), self.assertRaises(ValueError):
                smoke.check_server("m01", bad)

    def test_migration_commands_are_fixed(self):
        good = "python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini upgrade head"
        smoke.check_migration("m05", good)
        for bad in (good.replace("m05", "m04"), good.replace("examples", "start"), good + " --sql",
                    good.replace("upgrade head", "revision -m x"), good.replace("alembic -c", "pip -c")):
            with self.subTest(command=bad), self.assertRaises(ValueError):
                smoke.check_migration("m05", bad)

    def test_test_commands_are_fixed(self):
        good = "python -m pytest -q inventory-service/steps/m07/examples/test_products.py"
        for command in (good, good.replace("examples/test_products.py", "start"), good.replace("examples/test_products.py", "solution")):
            smoke.check_command("m07", command)
        for bad in (good.replace("m07", "m06"), good + " -k x", good.replace("examples/", "../"), good.replace("test_products", "conftest"),
                    good.replace("pytest -q", "pytest"), good.replace("examples/test_products.py", "examples")):
            with self.subTest(command=bad), self.assertRaises(ValueError):
                smoke.check_command("m07", bad)

    def test_compare_reports_each_difference(self):
        case = {"status": 201, "type": "application/json", "headers": {"location": "/x"}, "body": "{}"}
        self.assertEqual(smoke.compare("x", case, (201, "application/json", {"location": "/x"}, "{}")), [])
        self.assertEqual(len(smoke.compare("x", case, (200, "text/plain", {}, "no"))), 4)

    def test_tokens_are_replaced_only_in_the_authorization_header(self):
        sent = []

        def call(url, method, path, headers, data):
            sent.append(headers)
            return 200, "application/json", {}, '{"access_token":"abc.def","token_type":"bearer"}'
        login = "curl -X POST http://127.0.0.1:8000/token"
        actual, token = smoke.exchange("", login, "m06", call, None)
        self.assertEqual((actual[3], token), ('{"access_token":"TOKEN","token_type":"bearer"}', "abc.def"))
        smoke.exchange("", 'curl http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN" -H "X-Text: TOKEN"', "m06", call, token)
        self.assertEqual(sent[-1], [("Authorization", "Bearer abc.def"), ("X-Text", "TOKEN")])
        with self.assertRaises(ValueError):
            smoke.exchange("", 'curl http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"', "m06", call, None)

    def test_unknown_module_is_rejected(self):
        for name in ("m00", "m13", "../m01"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                smoke.load_cases(name)


if __name__ == "__main__":
    unittest.main()
