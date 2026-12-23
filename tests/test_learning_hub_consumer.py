import copy
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import learning_hub_consumer as hub
from scripts.learning_hub_consumer import LIMITS, REFERENCE_LOCK, Rejected, choose, path_errors, validate

ROOT = Path(__file__).resolve().parent.parent
LOCK = json.loads((ROOT / REFERENCE_LOCK).read_text(encoding="utf-8"))
GIT_ENV = dict({k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
               GIT_AUTHOR_NAME="Fixture", GIT_AUTHOR_EMAIL="fixture@example.invalid",
               GIT_COMMITTER_NAME="Fixture", GIT_COMMITTER_EMAIL="fixture@example.invalid",
               GIT_AUTHOR_DATE="2026-01-01T00:00:00Z", GIT_COMMITTER_DATE="2026-01-01T00:00:00Z",
               GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)


def git(repo, *args, data=None):
    return subprocess.run(["git", "-C", str(repo)] + list(args), input=data, capture_output=True, check=True,
                          env=GIT_ENV).stdout.decode().strip()


def has_object(object_id):
    return subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", object_id + "^{commit}"],
                          capture_output=True).returncode == 0


def lock_bytes(lock):
    return json.dumps(lock).encode("utf-8")


class Synthetic:
    """A throwaway repository whose trees are built with Git plumbing, so modes and names are exact."""

    def __init__(self):
        self.folder = tempfile.mkdtemp(prefix="hub-fixture-")
        git(self.folder, "init", "-q")

    def close(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def blob(self, data):
        return git(self.folder, "hash-object", "-w", "--stdin", data=data)

    def tree(self, entries):
        """entries: {name: bytes | dict | (mode, bytes)}"""
        lines = []
        for name, value in sorted(entries.items()):
            if isinstance(value, dict):
                lines.append("040000 tree %s\t%s" % (self.tree(value), name))
            else:
                mode, data = value if isinstance(value, tuple) else ("100644", value)
                kind = "commit" if mode == "160000" else "blob"
                object_id = data if kind == "commit" else self.blob(data)
                lines.append("%s %s %s\t%s" % (mode, kind, object_id, name))
        return git(self.folder, "mktree", "--missing", data="\n".join(lines).encode() + b"\n")

    def commit(self, entries):
        tree = self.tree(entries)
        return git(self.folder, "commit-tree", tree, "-m", "fixture"), tree

    def lock(self, entries, **blobs):
        revision, tree = self.commit(entries)
        lock = copy.deepcopy(LOCK)
        lock.update(revision=revision, tree=tree)
        flat = {}

        def walk(prefix, node):
            for name, value in node.items():
                if isinstance(value, dict):
                    walk(prefix + name + "/", value)
                elif not isinstance(value, tuple):
                    flat[prefix + name] = git(self.folder, "hash-object", "--stdin", data=value)
        walk("", entries)
        lock["blobs"] = {p: flat.get(p, "0" * 40) for p in LOCK["blobs"]}
        lock["blobs"].update(blobs)
        return lock


def minimal():
    """Data files at the eight locked paths; enough to reach the semantic checks."""
    entries = {}
    for path in LOCK["blobs"]:
        put(entries, path, b"{}\n")
    put(entries, hub.SCHEMA, (ROOT / hub.SCHEMA).read_bytes())
    return entries


def put(entries, path, data):
    """Set (or, with None, remove) one file of a nested {name: bytes | dict} tree."""
    *folders, name = path.split("/")
    for folder in folders:
        entries = entries.setdefault(folder, {})
    if data is None:
        del entries[name]
    else:
        entries[name] = data


class LearningHubConsumerTests(unittest.TestCase):
    def setUp(self):
        self.repo = Synthetic()
        self.addCleanup(self.repo.close)
        self.before = set(Path(tempfile.gettempdir()).glob("hub-stage-*"))

    def tearDown(self):
        self.assertEqual(set(Path(tempfile.gettempdir()).glob("hub-stage-*")), self.before, "staging left behind")

    def rejected(self, lock, repository=None, limits=LIMITS):
        with self.assertRaises(Rejected) as caught:
            validate(repository or self.repo.folder, lock_bytes(lock) if isinstance(lock, dict) else lock, limits)
        return str(caught.exception)

    def require_pin(self):
        if not has_object(LOCK["revision"]):
            if os.environ.get("LEARNING_HUB_REQUIRE_PIN") == "1":
                self.fail("the pinned commit is missing from this checkout")
            self.skipTest("pinned commit not in this checkout")

    def test_reference_pin_passes(self):
        self.require_pin()
        head = git(ROOT, "rev-parse", "HEAD")
        status = git(ROOT, "status", "--porcelain")
        summary = validate(ROOT, (ROOT / REFERENCE_LOCK).read_bytes())
        self.assertEqual(summary["revision"], LOCK["revision"])
        self.assertEqual(summary["tree"], LOCK["tree"])
        self.assertEqual((summary["files"], summary["entries"]), (830, 106))
        self.assertEqual(validate(ROOT, (ROOT / REFERENCE_LOCK).read_bytes()), summary)       # repeatable
        self.assertEqual((git(ROOT, "rev-parse", "HEAD"), git(ROOT, "status", "--porcelain")), (head, status))
        self.assertEqual(hub.main(["--repository", str(ROOT), "--lock", str(ROOT / REFERENCE_LOCK)]), 0)

    def test_lock_must_be_strict_and_supported(self):
        cases = {
            "duplicate key": lock_bytes(LOCK)[:-1] + b', "guideId": "fastapi-study-guide"}',
            "not JSON": b"lockVersion: 1.0.0",
            "not UTF-8": b'{"lockVersion": "\xff"}',
            "deep nesting": b"[" * 200000,
            "NaN": lock_bytes(LOCK).replace(b'"1.0.0"', b"NaN", 1),
        }
        for name, data in cases.items():
            with self.subTest(case=name):
                self.assertIn("lock", self.rejected(data))
        edits = {
            "extra field": lambda l: l.update(note="x"),
            "missing tree": lambda l: l.pop("tree"),
            "abbreviated revision": lambda l: l.update(revision=l["revision"][:12]),
            "uppercase revision": lambda l: l.update(revision=l["revision"].upper()),
            "symbolic revision": lambda l: l.update(revision="HEAD"),
            "lock version": lambda l: l.update(lockVersion="2.0.0"),
            "other guide": lambda l: l.update(guideId="git-study-guide"),
            "manifest version": lambda l: l["versions"].update(manifest="0.2.0"),
            "extra version": lambda l: l["versions"].update(site="1.0.0"),
            "numeric version": lambda l: l["versions"].update(inventoryService=1),
            "extra blob": lambda l: l["blobs"].update({"README.md": "0" * 40}),
            "missing blob": lambda l: l["blobs"].pop("reference/catalog.json"),
        }
        for name, edit in edits.items():
            lock = copy.deepcopy(LOCK)
            edit(lock)
            with self.subTest(case=name):
                self.assertIn("revision-lock.schema.json", self.rejected(lock))

    def test_published_schema_anchors_object_ids(self):
        # External consumers use standard JSON Schema, where pattern matches a substring.
        schema = json.loads((ROOT / hub.LOCK_SCHEMA).read_text(encoding="utf-8"))
        patterns = [schema["properties"]["revision"]["pattern"], schema["properties"]["tree"]["pattern"]]
        patterns += [node["pattern"] for node in schema["properties"]["blobs"]["properties"].values()]
        self.assertEqual(len(patterns), 10)
        for pattern in patterns:
            for bad in ("a" * 41, "x" + "a" * 40, "a" * 39, "A" * 40):
                with self.subTest(pattern=pattern, bad=bad):
                    self.assertIsNone(re.search(pattern, bad))
            self.assertIsNotNone(re.search(pattern, "a" * 40))
            # Python's $ also matches before a final newline; the local validator uses fullmatch.
            self.assertIsNone(re.fullmatch(pattern, "a" * 40 + "\n"))

    def test_commit_and_tree_must_match(self):
        lock = self.repo.lock(minimal())
        self.assertIn("cat-file", self.rejected(dict(lock, revision="1" * 40)))          # absent: never fetched
        other = self.repo.lock(dict(minimal(), extra=b"x"))
        self.assertIn("tree differs", self.rejected(dict(lock, tree=other["tree"])))   # mixed revision
        self.assertIn("not a commit", self.rejected(dict(lock, revision=lock["tree"])))

    def test_only_regular_files(self):
        for mode, value in (("120000", b"curriculum/manifest.json"), ("100755", b"#!/bin/sh\n"),
                            ("160000", "1" * 40)):                       # a submodule commit that is not here
            with self.subTest(mode=mode):
                lock = self.repo.lock(dict(minimal(), odd=(mode, value)))
                self.assertIn("mode " + mode, self.rejected(lock))

    def test_unsafe_paths_and_collisions(self):
        for entries in ({"README.md": b"a", "readme.md": b"b"}, {"Docs": b"a", "docs": {"x.md": b"b"}},
                        {"con.txt": b"x"}, {"a b.md": b"x"}, {"trail.": b"x"}, {"-flag": b"x"},
                        {"HubExtra": {"a.md": b"a"}, "hubextra": {"b.md": b"b"}}):
            with self.subTest(entries=sorted(entries)):
                lock = self.repo.lock(dict(minimal(), **entries))
                self.assertRegex(self.rejected(lock), "unsafe path|collision")
        self.assertEqual(path_errors(["docs/a.md", "docs/b.md", "README.md"]), [])
        self.assertTrue(path_errors(["a/../b"]))
        self.assertTrue(path_errors(["/abs"]))
        self.assertEqual(path_errors(["a" * hub.PATH_MAX]), [])
        self.assertTrue(path_errors(["a" * (hub.PATH_MAX + 1)]))
        # Git accepts this name, and Linux does not: the current lock stays.
        lock = self.repo.lock(dict(minimal(), **{"a" * 256: b"x"}))
        self.assertIn("unsafe path", self.rejected(lock))
        self.assertTrue(path_errors(["a\\b"]))
        # Directory spellings collide too, at any depth, even when the file names differ.
        self.assertTrue(path_errors(["HubExtra/a.md", "hubextra/b.md"]))
        self.assertTrue(path_errors(["docs/Specs/a.md", "docs/specs/b/c.md"]))
        self.assertEqual(path_errors(["docs/specs/a.md", "docs/specs/b/c.md"]), [])

    def test_staging_failure_keeps_the_current_lock(self):
        current, candidate = object(), self.repo.lock(minimal())
        for target in ("stage", "check_content"):
            with self.subTest(target=target), patch.object(hub, target, side_effect=OSError(28, "No space left")):
                self.assertIn("could not be read or staged: No space left", self.rejected(candidate))
                self.assertIs(choose(current, candidate, lambda lock: validate(self.repo.folder, lock_bytes(lock))),
                              current)
        # An incomplete clone: the tree names a blob that is not there.
        entries = minimal()
        lock = self.repo.lock(entries)
        tree = git(self.repo.folder, "ls-tree", lock["tree"]) + "\n100644 blob %s\tabsent.md\n" % ("1" * 40)
        lock["tree"] = git(self.repo.folder, "mktree", "--missing", data=tree.encode())
        lock["revision"] = git(self.repo.folder, "commit-tree", lock["tree"], "-m", "fixture")
        self.assertIn("file missing from the repository: absent.md", self.rejected(lock))
        self.assertIs(choose(current, lock, lambda lock: validate(self.repo.folder, lock_bytes(lock))), current)
        self.assertIs(choose(current, b"[" * 200000, lambda lock: validate(self.repo.folder, lock)), current)

    def test_locked_blobs_must_match(self):
        entries = minimal()
        lock = self.repo.lock(entries)
        changed = self.repo.lock(dict(entries, reference={"catalog.json": b"[]\n"}))
        changed["blobs"] = lock["blobs"]
        self.assertIn("locked blob differs: reference/catalog.json", self.rejected(changed))
        missing = dict(entries)
        del missing["quizzes"]
        self.assertIn("locked blob differs: quizzes/bank.json", self.rejected(self.repo.lock(missing)))

    def test_blob_bytes_are_hashed_again(self):
        class Corrupted(hub.Git):
            def run(self, *args, data=None):
                output = super().run(*args, data=data)
                return output.replace(b"{}", b"[]", 1) if args[0] == "cat-file" and data else output
        with patch.object(hub, "Git", Corrupted):
            self.assertIn("blob does not match its ID", self.rejected(self.repo.lock(minimal())))

    def test_resource_limits(self):
        lock = self.repo.lock(dict(minimal(), big=b"x" * 2048, more={str(i): b"y" for i in range(6)}))
        self.assertIn("file too large", self.rejected(lock, limits=dict(LIMITS, blob=1024)))
        self.assertIn("limit", self.rejected(lock, limits=dict(LIMITS, files=5)))
        self.assertIn("limit", self.rejected(lock, limits=dict(LIMITS, bytes=1024)))
        self.assertIn("time limit", self.rejected(lock, limits=dict(LIMITS, total=0)))

    def test_tree_listing_is_bounded_while_streaming(self):
        # Six objects expand to 16**4 = 65,536 listed files through shared subtrees.
        node = self.repo.tree({format(i, "x"): b"x" for i in range(16)})
        for _ in range(3):
            lines = "".join("040000 tree %s\t%x\n" % (node, i) for i in range(16))
            node = git(self.repo.folder, "mktree", data=lines.encode())
        revision = git(self.repo.folder, "commit-tree", node, "-m", "fixture")
        lock = dict(copy.deepcopy(LOCK), revision=revision, tree=node)
        made = []

        class Counting(hub.Git):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                made.append(self)
        with patch.object(hub, "Git", Counting):
            self.assertIn("file or size limit", self.rejected(lock))
        # Git is stopped after about 1,025 records (~70 KiB), far from the 4.5 MB full listing.
        self.assertLessEqual(made[0].streamed, 4 * hub.CHUNK)
        # One record longer than the bound is refused without buffering it.
        long_name = "a" * (hub.RECORD_MAX + 10)
        lock = self.repo.lock(dict(minimal(), **{long_name: b"x"}))
        self.assertIn("tree entry too long", self.rejected(lock))

    def test_semantic_checks_run_on_staged_bytes(self):
        # Structure passes, so the trusted validators decide; data is never executed.
        self.assertIn("manifest guide or version", self.rejected(self.repo.lock(minimal())))
        entries = minimal()
        put(entries, hub.SCHEMA, b"{}\n")
        self.assertIn("trusted tooling schema", self.rejected(self.repo.lock(entries)))
        entries = minimal()
        manifest = (ROOT / hub.MANIFEST).read_bytes()
        put(entries, hub.MANIFEST, manifest)
        self.assertIn("Inventory Service version", self.rejected(self.repo.lock(entries)))
        put(entries, hub.CONTRACT, (ROOT / hub.CONTRACT).read_bytes())
        self.assertIn("curriculum validation", self.rejected(self.repo.lock(entries)))
        put(entries, hub.MANIFEST, manifest.replace(b'"0.1.0"', b'"0.1.1"', 1))
        self.assertIn("manifest guide or version", self.rejected(self.repo.lock(entries)))
        put(entries, "quizzes/bank.json", b'{"questions": [], "questions": []}')
        self.assertIn("duplicate JSON key", self.rejected(self.repo.lock(entries)))
        put(entries, "quizzes/bank.json", b"[" * 200000)
        self.assertIn("content contract error", self.rejected(self.repo.lock(entries)))

    def changed(self, **files):
        """A lock for the pinned commit with some files changed, in a throwaway repository that borrows its objects."""
        objects = Path(git(ROOT, "rev-parse", "--path-format=absolute", "--git-path", "objects")).as_posix()
        Path(self.repo.folder, ".git/objects/info/alternates").write_bytes(objects.encode("utf-8") + b"\n")

        def rebuild(tree, edits):
            lines = {}
            for line in git(self.repo.folder, "ls-tree", tree).split("\n"):
                meta, name = line.split("\t")
                lines[name] = meta
            for name in {path.split("/")[0] for path in edits}:
                inner = {path.split("/", 1)[1]: data for path, data in edits.items() if path.startswith(name + "/")}
                if inner:
                    lines[name] = "040000 tree " + rebuild(lines[name].split()[2], inner)
                elif edits[name] is None:
                    del lines[name]
                else:
                    lines[name] = "100644 blob " + self.repo.blob(edits[name])
            return git(self.repo.folder, "mktree", data="".join(
                "%s\t%s\n" % (meta, name) for name, meta in lines.items()).encode())
        tree = rebuild(LOCK["tree"], files)
        lock = copy.deepcopy(LOCK)
        lock.update(revision=git(self.repo.folder, "commit-tree", tree, "-m", "fixture"), tree=tree)
        lock["blobs"] = {path: git(self.repo.folder, "rev-parse", tree + ":" + path) for path in LOCK["blobs"]}
        return lock

    def pinned(self, path):
        return subprocess.run(["git", "-C", str(ROOT), "show", LOCK["revision"] + ":" + path],
                              capture_output=True, check=True).stdout

    def test_one_changed_file_of_the_real_guide_is_enough(self):
        self.require_pin()
        lesson, page = "modules/m00/what-is-fastapi/README.md", "reference/middleware/README.es.md"
        quiz, mock = "quizzes/junior/README.pt-BR.md", "interviews/mocks/senior/README.md"
        manifest = self.pinned(hub.MANIFEST)
        # A consistent guide with one planned entry is a valid repository, but not a guide to publish.
        value = json.loads(manifest)
        last = value["modules"][-1]["entries"][-1]
        value["status"], last["status"] = "in-progress", "planned"
        planned = {path: None for path in last["localizedPaths"].values()}
        planned[hub.MANIFEST] = json.dumps(value).encode("utf-8")
        cases = {
            "lesson removed": ({lesson: None}, "curriculum validation"),
            "lesson without title": ({lesson: b"# Other\n"}, "curriculum validation"),
            "reference page": ({page: self.pinned(page) + b"More.\n"}, "page does not match its catalog: " + page),
            "quiz page": ({quiz: self.pinned(quiz) + b"More.\n"}, "page does not match its catalog: " + quiz),
            "mock page": ({mock: self.pinned(mock) + b"More.\n"}, "page does not match its catalog: " + mock),
            "question lost": ({"quizzes/bank.json": b'{"questions": []}\n'}, "content contract error"),
            "wrong guide status": ({hub.MANIFEST: manifest.replace(b'"published"', b'"in-progress"', 1)},
                                   "curriculum validation"),
            "entry still planned": (planned, "not completely published"),
        }
        for name, (files, expected) in cases.items():
            with self.subTest(case=name):
                self.assertIn(expected, self.rejected(self.changed(**files)))

    def test_cli_reports_a_bounded_failure(self):
        folder = tempfile.mkdtemp(prefix="hub-lock-")
        self.addCleanup(shutil.rmtree, folder, True)
        path = Path(folder, "lock.json")
        path.write_bytes(lock_bytes(dict(LOCK, revision="f" * 40)))
        with patch("builtins.print") as printed:
            self.assertEqual(hub.main(["--repository", self.repo.folder, "--lock", str(path)]), 1)
        message = printed.call_args[0][0]
        self.assertTrue(message.startswith("Learning Hub snapshot: FAIL: "))
        self.assertLessEqual(len(message), 230)
        self.assertEqual(hub.reason("x" * 500)[-3:], "...")
        self.assertEqual(hub.reason("a\nb\x1b"), "a?b?")

    def test_rollback_keeps_the_last_accepted_lock(self):
        self.require_pin()
        current = copy.deepcopy(LOCK)
        # A distinct and valid candidate: the pinned commit with another changelog.
        candidate = self.changed(**{"CHANGELOG.md": b"# Changelog\n"})

        def check(lock):
            return validate(self.repo.folder, lock_bytes(lock))
        first = check(current)
        broken = [dict(copy.deepcopy(candidate), tree=LOCK["tree"]),
                  dict(copy.deepcopy(candidate), blobs=dict(candidate["blobs"], **{hub.MANIFEST: "0" * 40})),
                  dict(copy.deepcopy(candidate), revision="2" * 40)]
        for bad in broken:
            with self.subTest(bad=bad["revision"][:7]):
                self.assertIs(choose(current, bad, check), current)                    # the current one is kept
        selected = choose(current, candidate, check)
        self.assertIs(selected, candidate)                                              # only after it passes
        self.assertNotEqual(check(selected)["inventory"], first["inventory"])
        self.assertIs(choose(selected, current, check), current)                        # back to the first
        self.assertEqual(check(current), first)                                         # with the same inventory


if __name__ == "__main__":
    unittest.main()
