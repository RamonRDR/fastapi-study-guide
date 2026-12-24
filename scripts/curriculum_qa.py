"""Final curriculum QA: locale parity, URL policy and leftover placeholders.

Every tracked Markdown document exists in English, Portuguese and Spanish.
This read-only check compares each trio line by line where the structure
must not drift between languages, and scans all of them for URLs outside the
guide's policy and for unfinished text.

- Same number of lines and the same heading levels, in the same order.
- The same code blocks in the same order with the same info strings. Blocks
  marked `text` hold prose or output and may be translated; every other block
  (bash, powershell, http, json, python, or none) must be byte-identical,
  because a command or a payload must not change with the language.
- In curriculum pages (modules, projects, reference, quizzes, challenges and
  interviews) the inline code spans are the same multiset in all languages.
- Every URL is loopback, a reserved example name or an allowed documentation
  host, and no page keeps TODO, TBD, FIXME or similar markers.

    python -m scripts.curriculum_qa

Exit 0 when nothing is found, 1 otherwise. It never runs any example.
"""
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

from scripts.presentation import allowed_urls, html_lines
from scripts.validate import ROOT

LOCALES = ("en", "pt-BR", "es")
ROOT_DOCS = ("AGENTS", "AUTHORS", "CHANGELOG", "CODE_OF_CONDUCT", "CONTRIBUTING", "README", "SECURITY", "SUPPORT")
CURRICULUM = ("modules/", "projects/", "reference/", "quizzes/", "challenges/", "interviews/")
TRANSLATABLE_BLOCK = "text"
# Any indentation opens a fence: 0-3 spaces is CommonMark, more happens inside list items.
# A backtick fence's info string may not contain a backtick; a tilde fence's may.
FENCE = re.compile(r"[ \t]*(?:(`{3,})([^`]*)|(~{3,})(.*))")
# Blockquote markers and list markers that may stand before a fence on the same line.
CONTAINER = re.compile(r"(?:[ \t]*(?:>|(?:[-*+]|\d{1,9}[.)])(?=[ \t])))*")
QUOTE = re.compile(r"(?:[ \t]*>[ \t]?)*")
# The supported Markdown subset. Anything outside it is refused, because the parity
# comparison could not see it: raw HTML (it could hide code), headings that do not start
# at column 0 (indented, quoted or listed), Setext underlines and thematic breaks, and
# inline code that is not a single-backtick span closed on the same line.
RAW_HTML = re.compile(r"<[A-Za-z!/?]")
LATE_HEADING = re.compile(r"#{1,6}(?:[ \t]|$)")
UNDERLINE = re.compile(r"[ \t]*(?:=+|-+|(?:[*_][ \t]*){3,})[ \t]*")
# Four or more columns of indentation (a tab counts as reaching column four).
INDENTED = re.compile(r"(?: {4}| {0,3}\t)[ \t]*\S")
HEADING = re.compile(r"(#{1,6})(?:[ \t]|$)")  # ATX: a space, a tab or nothing may follow
INLINE = re.compile(r"`([^`\n]+)`")
URL = re.compile(r"\b[a-z][a-z0-9+.-]*://[^\s)>`\"']+", re.IGNORECASE)  # schemes are case-insensitive
# Case-sensitive on purpose: "todo" is ordinary Portuguese and Spanish. XXX-999 is a fictional SKU.
PLACEHOLDER = re.compile(r"\b(TODO|TBD|FIXME|XXX(?!-\d))\b|[Ll]orem ipsum")
LOOPBACK = {"127.0.0.1", "localhost", "[::1]", "::1"}
DOCUMENTATION_HOSTS = {"json-schema.org"}
# Generic syntax illustrations such as http://user:password@host/ use the placeholder name host.
PLACEHOLDER_HOSTS = {"host"}
# Practice databases: one file in the current folder, or a database in memory. Never a server or an absolute path.
SQLITE = re.compile(r"sqlite://(?:/[A-Za-z0-9_-]+\.db)?")
# The only address of the internet that a reader is asked to clone.
REPOSITORY = "https://github.com/RamonRDR/fastapi-study-guide.git"

# The related guides register is the only document that links other guides, always at a published release.
RELATED = "docs/specs/learning-hub-foundation/related-guides"
RELATED_URL = re.compile(
    r"(https://github\.com/RamonRDR/(?:python-study-guide/blob/v2\.0\.0"
    r"|(?:git|sql|terminal-cli|http-api|fastapi|software-testing)-study-guide/blob/v1\.0\.0)"
    r"/(?:[a-z0-9-]+/)+(?:README|(?:0007-)?integration-contract))(|\.pt-BR|\.es)\.md")


def tracked_markdown(root):
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", "*.md"], capture_output=True, check=True)
    return sorted(p for p in out.stdout.decode("utf-8").split("\0") if p)


def trios(paths):
    """Group tracked documents into {English path: {locale: path}}; report documents without a full trio."""
    present, groups, errors = set(paths), {}, []
    for path in paths:
        if path.endswith((".pt-BR.md", ".es.md")):
            continue
        name = path[:-3]
        if path.count("/") == 0 and name in ROOT_DOCS:
            other = {"pt-BR": "docs/localized/%s.pt-BR.md" % name, "es": "docs/localized/%s.es.md" % name}
        elif path == ".github/pull_request_template.md":
            continue  # GitHub shows one template; it is English by design.
        else:
            other = {"pt-BR": name + ".pt-BR.md", "es": name + ".es.md"}
        groups[path] = dict(other, en=path)
        errors += ["missing %s translation of %s" % (loc, path) for loc, p in other.items() if p not in present]
    covered = {p for group in groups.values() for p in group.values()}
    errors += ["translation without English source: " + p for p in paths
               if p not in covered and p != ".github/pull_request_template.md"]
    return groups, errors


def blocks(text):
    """Split a document into (prose lines, [(info, body)]).

    Prose lines indented by four spaces or a tab are indented code in Markdown,
    so each run of them is returned as a block with the info string "indented".
    """
    prose, found = scan(text)
    return [line for _, line in prose], found


def scan(text):
    """Like blocks(), with each prose line paired with its 1-based line number."""
    prose, found, fence = [], [], None
    for number, line in enumerate(text.split("\n"), 1):
        content = line[CONTAINER.match(line).end():]
        match = FENCE.fullmatch(content.rstrip())
        if fence is None and match:
            fence, info, body = match[1] or match[3], (match[2] if match[1] else match[4]).strip(), []
        elif fence is not None and content.strip() and set(content.strip()) == {fence[0]} and len(content.strip()) >= len(fence):
            found.append((info, "\n".join(body)))
            fence = None
        elif fence is not None:
            body.append(line)
        elif INDENTED.match(line[QUOTE.match(line).end():]):
            if prose and prose[-1][1] is INDENTED:
                found[-1] = ("indented", found[-1][1] + "\n" + line)
            else:
                found.append(("indented", line))
            prose.append((number, INDENTED))  # marks the run; removed below
        else:
            prose.append((number, line))
    if fence is not None:
        found.append((info, None))
    return [(n, line) for n, line in prose if line is not INDENTED], found


def parity_errors(group, texts):
    """Compare one trio; texts maps locale to document text."""
    errors, en = [], group["en"]
    lines = {loc: texts[loc].split("\n") for loc in LOCALES}
    if len({len(v) for v in lines.values()}) > 1:
        errors.append("%s: line counts differ %s" % (en, [len(lines[loc]) for loc in LOCALES]))
    split = {loc: blocks(texts[loc]) for loc in LOCALES}
    shapes = {loc: [HEADING.match(l)[1] for l in split[loc][0] if HEADING.match(l)] for loc in LOCALES}
    if not shapes["en"] == shapes["pt-BR"] == shapes["es"]:
        errors.append("%s: heading structure differs" % en)
    found = {loc: split[loc][1] for loc in LOCALES}
    if any(body is None for loc in LOCALES for _, body in found[loc]):
        errors.append("%s: unclosed code block" % en)
    elif len({len(v) for v in found.values()}) > 1:
        errors.append("%s: code block counts differ %s" % (en, [len(found[loc]) for loc in LOCALES]))
    else:
        for index, trio in enumerate(zip(*(found[loc] for loc in LOCALES)), 1):
            if len({info for info, _ in trio}) > 1:
                errors.append("%s: code block %d info strings differ" % (en, index))
            elif trio[0][0] == "indented" and len({body for _, body in trio}) > 1:
                errors.append("%s: indented code differs between languages (block %d)" % (en, index))
            elif trio[0][0] != TRANSLATABLE_BLOCK and len({body for _, body in trio}) > 1:
                errors.append("%s: code block %d (%s) differs between languages" % (en, index, trio[0][0] or "plain"))
    # The presentation gate checks locale-specific navigation destinations and their counts.
    urls = {}
    for loc in LOCALES:
        approved = allowed_urls(group[loc])
        urls[loc] = Counter(related_url(group[loc], url) or url for url in urls_in(texts[loc]) if url not in approved)
    for loc in ("pt-BR", "es"):
        if urls[loc] != urls["en"]:
            changed = sorted((urls[loc] - urls["en"]) + (urls["en"] - urls[loc]))
            errors.append("%s: URLs differ in %s: %s" % (en, loc, ", ".join(changed[:3])))
    if en.startswith(CURRICULUM):
        spans = {loc: Counter(INLINE.findall("\n".join(split[loc][0]))) for loc in LOCALES}
        for loc in ("pt-BR", "es"):
            if spans[loc] != spans["en"]:
                changed = sorted((spans[loc] - spans["en"]) + (spans["en"] - spans[loc]))
                errors.append("%s: inline code differs in %s: %s" % (en, loc, ", ".join(changed[:3])))
    return errors


def urls_in(text):
    """Every URL in the text, without sentence punctuation after it."""
    return [raw.rstrip(".,;:'") for raw in URL.findall(text)]


def related_url(path, url):
    """The language-neutral address of a register link in the language of the page, or None."""
    match = RELATED_URL.fullmatch(url)
    return match[1] if match and path == RELATED + match[2] + ".md" else None


def url_errors(path, text):
    errors = []
    approved = allowed_urls(path)
    for url in urls_in(text):
        if url in approved or url == REPOSITORY or SQLITE.fullmatch(url) or related_url(path, url):
            continue
        try:
            parts = urlsplit(url)
            host = (parts.hostname or "").lower()
        except ValueError:
            errors.append("%s: malformed URL %s" % (path, url))
            continue
        if parts.scheme not in ("http", "https"):
            errors.append("%s: unexpected URL scheme %s" % (path, url))
        elif host in LOOPBACK or host in PLACEHOLDER_HOSTS:
            continue
        elif host == "example.com" or host.endswith((".example.com", ".example", ".invalid", ".test")):
            # The reserved names never resolve, and some lessons need http to show a redirect or an origin.
            if parts.scheme != "https" and host.endswith("example.com"):
                errors.append("%s: example URL without https %s" % (path, url))
        elif host in DOCUMENTATION_HOSTS:
            if parts.scheme != "https":
                errors.append("%s: documentation URL without https %s" % (path, url))
        else:
            errors.append("%s: URL outside the guide policy %s" % (path, url))
    return errors


def subset_errors(path, text):
    """Report prose that falls outside the supported Markdown subset."""
    errors = []
    # Only the exact generated README header and roadmap may hold HTML; the presentation gate checks them.
    container_lines = html_lines(path, text)
    for number, line in scan(text)[0]:
        content = line[CONTAINER.match(line).end():].lstrip(" \t")
        quoted = line[QUOTE.match(line).end():]
        if "\r" in line:
            problem = "carriage return; use LF line endings"
        elif "``" in line or line.count("`") % 2:
            problem = "inline code must be one single-backtick span closed on the same line"
        elif number not in container_lines and RAW_HTML.search(INLINE.sub("", line)):
            problem = "raw HTML; use Markdown"
        elif LATE_HEADING.match(content) and not line.startswith("#"):
            problem = "heading must start at column 0"
        elif quoted.strip() and UNDERLINE.fullmatch(quoted):
            problem = "Setext heading or thematic break; use an ATX heading"
        else:
            continue
        errors.append("%s:%d: unsupported Markdown: %s" % (path, number, problem))
    return errors


def check(root=ROOT, read=None):
    """Return (errors, counts) for the tracked Markdown of the repository."""
    read = read or (lambda p: (Path(root) / p).read_text(encoding="utf-8"))
    paths = tracked_markdown(root)
    groups, errors = trios(paths)
    texts = {}
    for path in paths:
        texts[path] = read(path)
        errors += url_errors(path, texts[path])
        errors += subset_errors(path, texts[path])
        for number, line in enumerate(texts[path].split("\n"), 1):
            if PLACEHOLDER.search(INLINE.sub("", line)):  # a marker quoted as `code` is a mention
                errors.append("%s:%d: unfinished text marker" % (path, number))
    compared = 0
    for group in groups.values():
        if all(p in texts for p in group.values()):
            errors += parity_errors(group, {loc: texts[group[loc]] for loc in LOCALES})
            compared += 1
    counts = {"documents": len(paths), "trios": compared,
              "curriculum": sum(1 for g in groups if g.startswith(CURRICULUM) and all(p in texts for p in groups[g].values())),
              "blocks": sum(len(blocks(texts[g])[1]) for g in groups if g in texts),
              "urls": sum(len(URL.findall(t)) for t in texts.values())}
    return errors, counts


def main():
    errors, counts = check()
    for error in errors:
        print(error, file=sys.stderr)
    print("Curriculum QA: %(documents)d documents, %(trios)d language trios (%(curriculum)d curriculum), "
          "%(blocks)d code blocks compared, %(urls)d URLs checked;" % counts, "%d findings." % len(errors))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
