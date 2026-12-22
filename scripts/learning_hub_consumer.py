"""Validate a pinned snapshot of this guide for the Learning Hub, without running it.

A revision lock (schemas/revision-lock.schema.json) names one commit, its tree,
the supported contract versions and the Git blob IDs of eight fixed data files.
This consumer reads that commit straight from a local Git object database, by
full object ID, with replacement objects, lazy fetches and network protocols
disabled. It never checks the commit out, never runs hooks or filters and never
imports or executes anything from the snapshot: every file is inert data.

It accepts the snapshot only if the lock is strict and supported, the commit
and tree match it, every tree entry is a regular file (mode 100644) at a safe
path within the size limits, the locked blobs match, the staged copy has
exactly the files of the tree with the bytes Git hashed, and the trusted
validators of this tooling find no error in the staged curriculum, catalogs and
generated pages.

    python -m scripts.learning_hub_consumer --repository PATH --lock PATH

Exit 0 on PASS, 1 on FAIL with one bounded reason. The staging directory is
private, disposable and removed before the command returns.
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time
from pathlib import Path

from scripts import assessment_pages, interview_pages, reference_pages
from scripts.validate import ROOT
from scripts.validate_curriculum import (MANIFEST, SCHEMA, parse_json, schema_errors, validate_manifest,
                                         windows_reserved_component)

LOCK_SCHEMA = "schemas/revision-lock.schema.json"
REFERENCE_LOCK = "tests/fixtures/learning-hub/reference-lock.json"
CONTRACT = "tests/fixtures/inventory-service/contract-cases.json"
LIMITS = {"files": 1024, "bytes": 16 * 1024 * 1024, "blob": 2 * 1024 * 1024, "seconds": 60, "total": 180}
RECORD_MAX = 4096        # bytes of one ls-tree record: mode, type, ID, size, path
PATH_MAX = 200           # characters of one path, so that it fits every system with a temporary folder before it
CHUNK = 65536            # bytes read from Git at a time
SAFE_PATH = re.compile(r"[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*")


class Rejected(Exception):
    """The snapshot or the lock is not acceptable; the message is the reason."""


def reason(text):
    """A bounded, printable reason."""
    text = "".join(c if c.isprintable() else "?" for c in str(text))
    return text if len(text) <= 200 else text[:197] + "..."


def read_lock(data, schema):
    """Parse and check a lock: strict UTF-8 JSON, exact shape, supported versions."""
    try:
        lock = parse_json(data.decode("utf-8"))
    except (UnicodeDecodeError, ValueError, RecursionError) as exc:      # too much nesting too
        raise Rejected("lock is not strict UTF-8 JSON: %s" % exc)
    errors = schema_errors(lock, schema)
    if errors:
        raise Rejected("lock does not match " + LOCK_SCHEMA + ": " + errors[0])
    return lock


class Git:
    """Run the trusted Git binary on a repository, read-only and offline."""

    def __init__(self, repository, limits):
        binary = shutil.which("git")
        if not binary:
            raise Rejected("git was not found")
        self.binary = os.path.abspath(binary)
        self.repository = str(Path(repository).resolve(strict=True))
        self.limits = limits
        self.deadline = time.monotonic() + limits["total"]
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0",
                        GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_ALLOW_PROTOCOL="none",
                        LC_ALL="C")

    def run(self, *args, data=None):
        left = self.deadline - time.monotonic()
        if left <= 0:
            raise Rejected("time limit reached")
        command = [self.binary, "--no-replace-objects", "-c", "protocol.allow=never", "-c", "core.fsmonitor=false",
                   "-C", self.repository] + list(args)
        try:
            done = subprocess.run(command, input=data, capture_output=True, shell=False, env=self.env,
                                  timeout=min(self.limits["seconds"], left), check=False)
        except subprocess.TimeoutExpired:
            raise Rejected("git %s timed out" % args[0])
        if done.returncode:
            raise Rejected("git %s failed: %s" % (args[0], done.stderr.decode("utf-8", "replace").strip()))
        return done.stdout

    def stream(self, *args, records, separator=b"\0"):
        """Yield the records of a Git command's output, stopping Git once more than `records` arrive.

        Memory stays bounded: output is read in chunks, one record may not exceed
        RECORD_MAX bytes, and the process is killed as soon as a limit is passed.
        """
        left = self.deadline - time.monotonic()
        if left <= 0:
            raise Rejected("time limit reached")
        command = [self.binary, "--no-replace-objects", "-c", "protocol.allow=never", "-c", "core.fsmonitor=false",
                   "-C", self.repository] + list(args)
        self.streamed = 0
        with tempfile.TemporaryFile() as errors:
            process = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=errors,
                                       shell=False, env=self.env)
            timer = threading.Timer(min(self.limits["seconds"], left), process.kill)
            timer.start()
            try:
                pending, count = b"", 0
                while True:
                    chunk = process.stdout.read1(CHUNK)
                    if not chunk:
                        break
                    self.streamed += len(chunk)
                    parts = (pending + chunk).split(separator)
                    pending = parts.pop()
                    if len(pending) > RECORD_MAX or any(len(part) > RECORD_MAX for part in parts):
                        raise Rejected("tree entry too long")
                    for part in parts:
                        count += 1
                        if count > records:
                            raise Rejected("snapshot exceeds the file or size limit")
                        yield part
                process.wait()
                if not timer.is_alive():
                    raise Rejected("git %s timed out" % args[0])
                if process.returncode:
                    errors.seek(0)
                    raise Rejected("git %s failed: %s" % (args[0], errors.read(400).decode("utf-8", "replace").strip()))
                if pending:
                    raise Rejected("git %s output is truncated" % args[0])
            finally:
                timer.cancel()
                if process.poll() is None:
                    process.kill()
                process.stdout.close()
                process.wait()


def path_errors(paths):
    """Paths must be safe relative POSIX paths without case or file/directory collisions."""
    errors, folded, directories = [], {}, {}
    for path in paths:
        parts = path.split("/")
        if (not SAFE_PATH.fullmatch(path) or any(p in (".", "..") for p in parts) or path.startswith("-")
                or windows_reserved_component(path) or any(p.endswith(".") for p in parts)
                or len(path) > PATH_MAX):
            errors.append("unsafe path: " + path)
        key = path.casefold()
        if key in folded:
            errors.append("case collision: %s and %s" % (folded[key], path))
        folded[key] = path
        for i in range(1, len(parts)):
            directory = "/".join(parts[:i])
            spelled = directories.setdefault(directory.casefold(), directory)
            if spelled != directory:
                errors.append("case collision: %s and %s" % (spelled, directory))
    errors += ["file/directory collision: " + folded[d] for d in sorted(directories.keys() & folded.keys())]
    return errors


def tree_entries(git, tree, limits):
    """List every entry of the tree as (path, blob id, size); only regular files are allowed."""
    entries, total = [], 0
    for record in git.stream("ls-tree", "-r", "-l", "-z", "--full-tree", tree, records=limits["files"]):
        meta, _, raw_path = record.partition(b"\t")
        mode, kind, object_id, size = meta.decode("ascii").split()
        try:
            path = raw_path.decode("utf-8")
        except UnicodeDecodeError:
            raise Rejected("path is not UTF-8")
        if mode != "100644" or kind != "blob":
            raise Rejected("only regular files are allowed, found mode %s at %s" % (mode, path))
        if not size.isdigit():      # Git writes BAD when the object is not in this repository
            raise Rejected("file missing from the repository: " + path)
        size = int(size)
        if size > limits["blob"]:
            raise Rejected("file too large: %s" % path)
        total += size
        entries.append((path, object_id, size))
        if len(entries) > limits["files"] or total > limits["bytes"]:
            raise Rejected("snapshot exceeds the file or size limit")
    errors = path_errors([p for p, _, _ in entries])
    if errors:
        raise Rejected(errors[0])
    return entries


def blob_id(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def stage(git, entries, folder):
    """Write each blob, read by full ID, into the private folder; return {path: bytes}."""
    wanted = b"".join(object_id.encode("ascii") + b"\n" for _, object_id, _ in entries)
    output = git.run("cat-file", "--batch", data=wanted)
    files, offset = {}, 0
    for path, object_id, size in entries:
        end = output.index(b"\n", offset)
        header = output[offset:end].decode("ascii").split()
        data = output[end + 1:end + 1 + size]
        offset = end + 2 + size
        if header != [object_id, "blob", str(size)] or blob_id(data) != object_id:
            raise Rejected("blob does not match its ID: " + path)
        target = Path(folder, *path.split("/"))
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, "xb") as handle:
            handle.write(data)
        files[path] = data
    staged = {Path(root, name).relative_to(folder).as_posix() for root, _, names in os.walk(folder) for name in names}
    if staged != set(files):
        raise Rejected("staged files differ from the tree")
    for path, data in files.items():
        if blob_id(Path(folder, *path.split("/")).read_bytes()) != blob_id(data):
            raise Rejected("staged copy changed: " + path)
    return files


def check_content(files, folder, lock, trusted_schema):
    """Run the trusted validators on the staged bytes; the code of the snapshot is never loaded."""
    try:
        if files[SCHEMA] != trusted_schema:
            raise Rejected("the snapshot schema differs from the trusted tooling schema")
        data = {path: parse_json(files[path].decode("utf-8")) for path in lock["blobs"]}
        manifest = data[MANIFEST]
        if manifest.get("guideId") != lock["guideId"] or manifest.get("schemaVersion") != lock["versions"]["manifest"]:
            raise Rejected("manifest guide or version differs from the lock")
        if data[CONTRACT].get("contractVersion") != lock["versions"]["inventoryService"]:
            raise Rejected("Inventory Service version differs from the lock")
        contents = {p: d.decode("utf-8") for p, d in files.items() if p.endswith(".md")}
        errors = validate_manifest(manifest, parse_json(trusted_schema.decode("utf-8")), list(files), contents)
        if errors:
            raise Rejected("curriculum validation: " + errors[0])
        if manifest["status"] != "published":
            raise Rejected("the guide is not completely published")
        for generator in (reference_pages, assessment_pages, interview_pages):
            for path in generator.outdated(Path(folder)):
                raise Rejected("page does not match its catalog: " + path)
    except (KeyError, IndexError, ValueError, TypeError, AttributeError, RecursionError) as exc:
        raise Rejected("content contract error: %s" % exc)
    return manifest


def validate(repository, lock_bytes, limits=LIMITS, tooling=ROOT):
    """Return a summary of an accepted snapshot, or raise Rejected."""
    lock = read_lock(lock_bytes, parse_json((tooling / LOCK_SCHEMA).read_text(encoding="utf-8")))
    trusted_schema = (tooling / SCHEMA).read_bytes()
    try:
        return snapshot(Git(repository, limits), lock, trusted_schema, limits)
    except (OSError, ValueError, LookupError, RecursionError) as exc:
        # An incomplete repository or a full disk is one more reason to refuse, never a crash.
        raise Rejected("the snapshot could not be read or staged: %s" % (getattr(exc, "strerror", None) or exc))


def snapshot(git, lock, trusted_schema, limits):
    """Check the locked commit step by step; see validate()."""
    if git.run("cat-file", "-t", lock["revision"]).strip() != b"commit":
        raise Rejected("revision is not a commit")
    tree = git.run("rev-parse", "--verify", "--end-of-options", lock["revision"] + "^{tree}").strip().decode("ascii")
    if tree != lock["tree"]:
        raise Rejected("tree differs from the lock")
    entries = tree_entries(git, lock["tree"], limits)
    ids = {path: object_id for path, object_id, _ in entries}
    for path, object_id in lock["blobs"].items():
        if ids.get(path) != object_id:
            raise Rejected("locked blob differs: " + path)
    folder = tempfile.mkdtemp(prefix="hub-stage-")
    try:
        os.chmod(folder, 0o700)
        files = stage(git, entries, folder)
        manifest = check_content(files, folder, lock, trusted_schema)
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    digest = hashlib.sha256("".join("%s %s\n" % (p, ids[p]) for p in sorted(ids)).encode()).hexdigest()
    entries_count = sum(len(m["entries"]) for m in manifest["modules"])
    return {"revision": lock["revision"], "tree": lock["tree"], "files": len(entries),
            "bytes": sum(len(d) for d in files.values()), "entries": entries_count, "inventory": digest}


def choose(current, candidate, check):
    """Select the candidate lock only after it passes; otherwise keep the current one."""
    try:
        check(candidate)
    except Rejected:
        return current
    return candidate


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--repository", required=True)
    parser.add_argument("--lock", required=True)
    args = parser.parse_args(argv)
    try:
        summary = validate(args.repository, Path(args.lock).read_bytes())
    except (Rejected, OSError, ValueError) as exc:
        print("Learning Hub snapshot: FAIL: " + reason(exc))
        return 1
    print("Learning Hub snapshot %s: PASS (%d files, %d bytes, %d entries, inventory %s)."
          % (summary["revision"][:12], summary["files"], summary["bytes"], summary["entries"],
             summary["inventory"][:12]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
