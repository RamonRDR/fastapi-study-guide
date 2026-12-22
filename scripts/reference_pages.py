"""Pages of the FastAPI reference, generated from reference/catalog.json.

The catalog is the only source: each entry has an ID, a name, a signature, the
lesson that teaches it, an executable example and its purpose in the three
languages. An entry with onlyHere is not taught in a lesson: its link shows the
subject that it belongs to. Uses only the standard library.

    python -m scripts.reference_pages          check that the pages match the catalog
    python -m scripts.reference_pages --write  write the pages again
"""
import json
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = "reference/catalog.json"
MANIFEST = "curriculum/manifest.json"
LOCALES = ("en", "pt-BR", "es")
ENTRY_ID = re.compile(r"[a-z][a-z0-9-]*\.[a-z][a-z0-9-]*")
FIELDS = {"id", "name", "signature", "lesson", "purpose", "example"}
COMMANDS = "uvicorn-options"
TEXTS = {
    "en": {"objective": "Objective", "use": "How to use this page", "navigation": "Navigation", "guide": "Guide",
           "home": "README.md", "previous": "Previous", "next": "Next", "signature": "Signature:", "lesson": "Lesson: ",
           "only": "Only in this reference. Related lesson: ",
           "code": "Each entry has its purpose, a signature with the most useful options, an example and the lesson that "
                   "teaches it. The examples are complete: copy one to a file and run it. When nothing is printed, every "
                   "`assert` is true. A function whose name starts with `test_` runs with `python -m pytest`.",
           "command": "Each entry has its purpose, the option, an example and the lesson that teaches it. Run the commands "
                      "in the folder of an application, or with `--app-dir`, and stop the server with Ctrl+C."},
    "pt-BR": {"objective": "Objetivo", "use": "Como usar esta página", "navigation": "Navegação", "guide": "Guia",
              "home": "docs/localized/README.pt-BR.md", "previous": "Anterior", "next": "Próxima",
              "signature": "Assinatura:", "lesson": "Lição: ",
              "only": "Só nesta referência. Lição relacionada: ",
              "code": "Cada entrada tem a finalidade, uma assinatura com as opções mais úteis, um exemplo e a lição que "
                      "ensina o assunto. Os exemplos são completos: copie um para um arquivo e execute-o. Quando nada é "
                      "impresso, todo `assert` é verdadeiro. Uma função cujo nome começa com `test_` roda com "
                      "`python -m pytest`.",
              "command": "Cada entrada tem a finalidade, a opção, um exemplo e a lição que ensina o assunto. Rode os "
                         "comandos na pasta de uma aplicação, ou com `--app-dir`, e pare o servidor com Ctrl+C."},
    "es": {"objective": "Objetivo", "use": "Cómo usar esta página", "navigation": "Navegación", "guide": "Guía",
           "home": "docs/localized/README.es.md", "previous": "Anterior", "next": "Siguiente", "signature": "Firma:",
           "lesson": "Lección: ", "only": "Solo en esta referencia. Lección relacionada: ",
           "code": "Cada entrada tiene la finalidad, una firma con las opciones más útiles, un ejemplo y la lección que "
                   "enseña el tema. Los ejemplos son completos: copia uno a un archivo y ejecútalo. Cuando no se imprime "
                   "nada, todo `assert` es verdadero. Una función cuyo nombre empieza con `test_` se ejecuta con "
                   "`python -m pytest`.",
           "command": "Cada entrada tiene la finalidad, la opción, un ejemplo y la lección que enseña el tema. Ejecuta los "
                      "comandos en la carpeta de una aplicación, o con `--app-dir`, y detén el servidor con Ctrl+C."},
}


def load(root=ROOT):
    """Return the entries of the catalog, by category, and the entries of the manifest, by ID."""
    manifest = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    known = {entry["id"]: entry for module in manifest["modules"] for entry in module["entries"]}
    catalog = json.loads((root / CATALOG).read_text(encoding="utf-8"))["entries"]
    return check(catalog, known), known


def check(catalog, known):
    categories = {key.split(".", 1)[1]: [] for key, entry in known.items() if entry["type"] == "reference-category"}
    seen = set()
    for entry in catalog:
        key = entry.get("id", "")
        category = key.split(".")[0]
        expected = FIELDS | ({"options"} if category == COMMANDS else set())
        if not ENTRY_ID.fullmatch(key) or key in seen or category not in categories:
            raise ValueError("invalid, duplicate or unknown reference ID: " + repr(key))
        if set(entry) - {"object", "onlyHere"} != expected or entry.get("onlyHere", True) is not True:
            raise ValueError(key + ": unexpected fields")
        texts = [entry["name"], entry["signature"], *entry["purpose"].values()]
        if tuple(entry["purpose"]) != LOCALES or not all(isinstance(t, str) and t.strip() == t != "" for t in texts):
            raise ValueError(key + ": empty text or missing locale")
        lesson = known.get(entry["lesson"])
        if lesson is None or lesson["type"] != "lesson" or lesson["status"] != "published":
            raise ValueError(key + ": the lesson is not published")
        if not entry["example"] or any("```" in line for line in entry["example"]):
            raise ValueError(key + ": invalid example")
        seen.add(key)
        categories[category].append(entry)
    for category, entries in categories.items():
        if len(entries) != known["m11." + category]["targetEntries"]:
            raise ValueError(category + ": the number of entries is not the target")
        if len({entry["name"] for entry in entries}) != len(entries):
            raise ValueError(category + ": duplicate name")
    return categories


def fence(language, text):
    return "```" + language + "\n" + text + "\n```"


def render(category, locale, categories, known):
    texts, order = TEXTS[locale], list(categories)
    page = known["m11." + category]
    folder = posixpath.dirname(page["localizedPaths"][locale])

    def link(entry, prefix=""):
        return "[%s%s](%s)" % (prefix, entry["titles"][locale], posixpath.relpath(entry["localizedPaths"][locale], folder))

    command = category == COMMANDS
    parts = ["# " + page["titles"][locale],
             "[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)",
             "## " + texts["objective"], page["objectives"][locale][0],
             "## " + texts["use"], texts["command" if command else "code"]]
    for entry in categories[category]:
        parts += ["## " + entry["name"], entry["purpose"][locale], texts["signature"],
                  fence("text", entry["signature"]),
                  fence("bash" if command else "python", "\n".join(entry["example"])),
                  texts["only" if "onlyHere" in entry else "lesson"] + link(known[entry["lesson"]])]
    position = order.index(category)
    navigation = ["[%s](%s)" % (texts["guide"], posixpath.relpath(texts["home"], folder))]
    if position:
        navigation.append(link(known["m11." + order[position - 1]], texts["previous"] + ": "))
    if position + 1 < len(order):
        navigation.append(link(known["m11." + order[position + 1]], texts["next"] + ": "))
    parts += ["## " + texts["navigation"], " · ".join(navigation)]
    return "\n\n".join(parts) + "\n"


def pages(root=ROOT):
    categories, known = load(root)
    return {known["m11." + category]["localizedPaths"][locale]: render(category, locale, categories, known)
            for category in categories for locale in LOCALES}


def outdated(root=ROOT):
    return [path for path, text in pages(root).items()
            if not (root / path).is_file() or (root / path).read_bytes().decode("utf-8").replace("\r\n", "\n") != text]


if __name__ == "__main__":
    if sys.argv[1:] == ["--write"]:
        for name, content in pages().items():
            (ROOT / name).parent.mkdir(parents=True, exist_ok=True)
            (ROOT / name).write_text(content, encoding="utf-8", newline="\n")
    elif sys.argv[1:]:
        raise SystemExit("usage: python -m scripts.reference_pages [--write]")
    different = outdated()
    for name in different:
        print("does not match the catalog: " + name, file=sys.stderr)
    print("Reference pages: %d files; %d errors." % (len(pages()), len(different)))
    raise SystemExit(bool(different))
