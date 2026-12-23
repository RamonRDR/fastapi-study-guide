"""README presentation and full curriculum index, generated from the manifest.

The header, the roadmap table and docs/curriculum*.md have one source: this file
and curriculum/manifest.json. Uses only the standard library, offline.

    python -m scripts.presentation          check the three READMEs and the three indexes
    python -m scripts.presentation --write  write the generated parts again
"""
import json
from pathlib import Path
import posixpath
import re
import sys
from html import escape
from urllib.parse import quote

from scripts.validate import ROOT, safe_target

READMES = {
    "en": "README.md",
    "pt-BR": "docs/localized/README.pt-BR.md",
    "es": "docs/localized/README.es.md",
}
LANGUAGES = (
    ("English", "English (EN)"),
    ("Português", "Português do Brasil (PT-BR)"),
    ("Español", "Español (ES)"),
)
GUIDES = (
    ("study-python", "python-study-guide", "Python"),
    ("study-git", "git-study-guide", "Git"),
    ("study-sql", "sql-study-guide", "SQL"),
    ("study-terminal", "terminal-cli-study-guide", "Terminal"),
    ("study-http-api", "http-api-study-guide", "HTTP & API"),
)
CREATOR = (
    ("LinkedIn", "https://www.linkedin.com/in/ramon-e-rodriguez/", "0A66C2"),
    ("Portfolio", "https://ramonrodriguez.com.br/", "334155"),
    ("RDR Labs", "https://rdrlabs.com.br/", "0F766E"),
    ("GitHub", "https://github.com/RamonRDR", "24292F"),
)
GITHUB = "https://github.com/RamonRDR"
REPO = GITHUB + "/fastapi-study-guide"
ACTIONS = REPO + "/actions/workflows/quality.yml"
# Evidence of the static counts: a successful run on main, read from its job logs.
RUN = "51204284530"
RUN_URL = f"{REPO}/actions/runs/{RUN}"
TREE = "88e1dc32"
MAIN = "38cf858"
DAY = ("2026", "12", "23")
UNIT_TESTS, RUNTIME_TESTS = 129, 33
BADGE_SIZE = 'width="207" height="34"'
LABELS = {
    "en": {
        "slogan": "Study. Understand. Practice.",
        "banner": "Ramon Rodriguez Learning Hub, FastAPI Study Guide. Pink lightning bolt "
                  "inside cyan code braces and hexagon, with an open book. Study. Understand. Practice.",
        "choose": "Choose your language", "available": "Available in 3 languages",
        "explore": "Explore Learning Hub", "study": "Study", "current": "Current guide",
        "related": "Related learning topics: FastAPI, Python, Git, SQL, Terminal and HTTP &amp; API",
        "creator": "Created and maintained by Ramon Rodriguez",
        "groups": ("Technology &amp; Continuous Integration", "Tools &amp; Dependencies", "Testing &amp; Execution",
                   "Documentation &amp; Repository Integrity", "Engineering &amp; Development"),
        "snapshot": "Verified quality snapshot: {run} on tree {tree}, main {main}, {year}-{month}-{day} UTC. "
                    "Counts are snapshots, not live metrics. Ubuntu and Windows run the same {tests} tests, {unit} of "
                    "the repository and {runtime} with FastAPI; do not sum the systems. macOS runs once a week and "
                    "before each release.",
        "table": ("ID", "Module", "First entry", "Entries"),
        "totals": ("Modules", "Published entries", "Projects", "Quizzes", "Challenges",
                   "Interview questions", "Mock interviews"),
        "index": ("Full curriculum", "All the published entries, in the order of study. The [README](%s) shows how to start."),
        "levels": ("Junior", "Mid-level", "Senior"),
    },
    "pt-BR": {
        "slogan": "Estude. Entenda. Pratique.",
        "banner": "Ramon Rodriguez Learning Hub, FastAPI Study Guide. Raio rosa "
                  "dentro de chaves de código e hexágono ciano, com um livro aberto. Estude. Entenda. Pratique.",
        "choose": "Escolha seu idioma", "available": "Disponível em 3 idiomas",
        "explore": "Explore o Learning Hub", "study": "Estude", "current": "Guia atual",
        "related": "Temas de estudo relacionados: FastAPI, Python, Git, SQL, Terminal e HTTP &amp; API",
        "creator": "Criado e mantido por Ramon Rodriguez",
        "groups": ("Tecnologia e integração contínua", "Ferramentas e dependências", "Testes e execução",
                   "Documentação e integridade do repositório", "Engenharia e desenvolvimento"),
        "snapshot": "Snapshot de qualidade verificado: {run} na árvore {tree}, main {main}, {day}/{month}/{year} UTC. "
                    "Contagens são snapshots, não métricas ao vivo. Ubuntu e Windows executam os mesmos {tests} testes, "
                    "{unit} do repositório e {runtime} com o FastAPI; não some os sistemas. O macOS executa uma vez por "
                    "semana e antes de cada release.",
        "table": ("ID", "Módulo", "Primeira entrada", "Entradas"),
        "totals": ("Módulos", "Entradas publicadas", "Projetos", "Quizzes", "Desafios",
                   "Perguntas técnicas", "Simulados"),
        "index": ("Currículo completo", "Todas as entradas publicadas, na ordem de estudo. O [README](%s) mostra como começar."),
        "levels": ("Júnior", "Pleno", "Sênior"),
    },
    "es": {
        "slogan": "Estudia. Comprende. Practica.",
        "banner": "Ramon Rodriguez Learning Hub, FastAPI Study Guide. Rayo rosa "
                  "dentro de llaves de código y hexágono cian, con un libro abierto. Estudia. Comprende. Practica.",
        "choose": "Elige tu idioma", "available": "Disponible en 3 idiomas",
        "explore": "Explora Learning Hub", "study": "Estudia", "current": "Guía actual",
        "related": "Temas de estudio relacionados: FastAPI, Python, Git, SQL, Terminal y HTTP &amp; API",
        "creator": "Creado y mantenido por Ramon Rodriguez",
        "groups": ("Tecnología e integración continua", "Herramientas y dependencias", "Pruebas y ejecución",
                   "Documentación e integridad del repositorio", "Ingeniería y desarrollo"),
        "snapshot": "Snapshot de calidad verificado: {run} en el árbol {tree}, main {main}, {day}/{month}/{year} UTC. "
                    "Los conteos son snapshots, no métricas en vivo. Ubuntu y Windows ejecutan las mismas {tests} pruebas, "
                    "{unit} del repositorio y {runtime} con FastAPI; no sumes los sistemas. macOS se ejecuta una vez por "
                    "semana y antes de cada release.",
        "table": ("ID", "Módulo", "Primera entrada", "Entradas"),
        "totals": ("Módulos", "Entradas publicadas", "Proyectos", "Quizzes", "Desafíos",
                   "Preguntas técnicas", "Simulaciones"),
        "index": ("Currículo completo", "Todas las entradas publicadas, en el orden de estudio. El [README](%s) muestra cómo empezar."),
        "levels": ("Junior", "Mid-level", "Senior"),
    },
}
SUFFIX = {"en": "", "pt-BR": ".pt-BR", "es": ".es"}
INDEXES = {locale: f"docs/curriculum{suffix}.md" for locale, suffix in SUFFIX.items()}
SENIORITY = ("junior", "mid-level", "senior")
# Files that hold the records of each total, and the key of their list.
RECORDS = (("quizzes/bank.json", "questions"), ("challenges/catalog.json", "challenges"),
           ("interviews/questions/bank.json", "questions"), ("interviews/mocks/catalog.json", "mocks"))
# Markdown link targets and HTML href/src attributes of the presentation.
TARGET = re.compile(r"\]\(([^)\s]+)\)|(?:href|src)=\"([^\"]+)\"")
HTTPS = re.compile(r"https://[^\s)\]\"]+")


def targets(text):
    return [markdown or attribute for markdown, attribute in TARGET.findall(text)]


def load(root, path):
    return json.loads((Path(root) / path).read_text(encoding="utf-8"))


def version(package):
    """The exact version of a package in the hashed lock."""
    lock = (ROOT / "requirements/runtime.txt").read_text(encoding="utf-8")
    return re.search(rf"(?m)^{re.escape(package)}==([^\s;\\]+)", lock)[1]


def relative(locale, path):
    return posixpath.relpath(path, posixpath.dirname(READMES[locale]) or ".")


def shield(label, value, color):
    return f"https://img.shields.io/badge/{'-'.join(quote(part, safe='') for part in (label, value, color) if part)}"


def image(src, alt, size=""):
    return f'<img src="{src}" alt="{escape(alt)}"{" " + size if size else ""} />'


def link(href, inner, title=""):
    return f'<a href="{href}"{f" title={chr(34)}{escape(title)}{chr(34)}" if title else ""}>{inner}</a>'


def shield_badge(alt, label, value, color, href=None):
    badge = f'<img alt="{escape(alt)}" src="{shield(label, value, color)}" />'
    return link(href, badge) if href else badge


def group(title, badges):
    return (f'<p align="center"><strong>{title}</strong></p>', '<p align="center">',
            *(f"  {badge}" for badge in badges), "</p>")


def header(locale):
    text = LABELS[locale]
    tests = UNIT_TESTS + RUNTIME_TESTS
    inventory = load(ROOT, "curriculum/manifest.json")["inventory"]
    projects, references = sum(inventory["projects"]), inventory["referenceEntries"]
    assets = "docs/assets/learning-hub/"
    nav = " · ".join(
        f"[{label}]({relative(locale, path)})" for (label, _), path in zip(LANGUAGES, READMES.values())
    )
    languages = [
        "  " + link(relative(locale, path), image(
            relative(locale, f"docs/assets/language-badges/language-{code.lower()}-v2.svg"), alt, BADGE_SIZE))
        for (_, alt), (code, path) in zip(LANGUAGES, READMES.items())
    ]
    hub_link = f"{GITHUB}/learning-hub/blob/main/{READMES[locale]}"
    guides = [
        "  " + link(f"{GITHUB}/{repo}/blob/main/{READMES[locale]}", image(
            relative(locale, f"{assets}{prefix}-{locale.lower()}.svg"), f"{text['study']} {name}", BADGE_SIZE))
        for prefix, repo, name in GUIDES
    ]
    guides.append("  " + link(relative(locale, READMES[locale]), image(
        relative(locale, f"{assets}study-fastapi-{locale.lower()}.svg"),
        f"{text['study']} FastAPI ({text['current']})", BADGE_SIZE), text["current"]))
    guides.append(f"  <br/><sub>{text['current']}: FastAPI</sub>")
    creators = ["  " + shield_badge(label, label, "", color, url) for label, url, color in CREATOR]
    run = link(RUN_URL, f"GitHub Actions run {RUN}")
    lock = relative(locale, "requirements/runtime.txt")
    groups = (
        (
            *(shield_badge(f"{name} {version(package)}", name, version(package), color, lock)
              for name, package, color in (("FastAPI", "fastapi", "BE185D"), ("Pydantic", "pydantic", "BE185D"),
                                           ("SQLAlchemy", "sqlalchemy", "176B87"))),
            shield_badge("Platforms Ubuntu · Windows · macOS", "Platforms", "Ubuntu · Windows · macOS", "334155",
                         relative(locale, f"docs/adr/0010-platform-compatibility{SUFFIX[locale]}.md")),
            shield_badge("License MIT", "License", "MIT", "2E7D32", relative(locale, "LICENSE")),
            link(ACTIONS, f'<img alt="GitHub Actions Quality" src="{ACTIONS}/badge.svg?branch=main" />'),
        ),
        (
            shield_badge("Python 3.12", "Python", "3.12", "3776AB",
                         relative(locale, ".github/workflows/quality.yml")),
            shield_badge("Dependencies exact versions and hashes", "Dependencies", "exact versions and hashes", "176B87", lock),
            shield_badge("No third-party API", "Third--party API", "none", "334155"),
        ),
        (
            *(shield_badge(f"{system} {tests} PASS", system, f"{tests} PASS", "2E7D32", RUN_URL)
              for system in ("Ubuntu", "Windows")),
            shield_badge("macOS weekly run", "macOS", "weekly run", "334155", ACTIONS),
        ),
        (
            shield_badge("Documentation EN · PT-BR · ES", "Documentation", "EN · PT--BR · ES", "176B87",
                         relative(locale, "scripts/curriculum_qa.py")),
            shield_badge("Curriculum QA PASS", "Curriculum QA", "PASS", "2E7D32", RUN_URL),
            shield_badge("Learning Hub contract PASS", "Learning Hub contract", "PASS", "2E7D32", RUN_URL),
            shield_badge("Visual assets PASS", "Visual assets", "PASS", "2E7D32", RUN_URL),
        ),
        (
            shield_badge(f"Practical projects {projects}", "Practical projects", str(projects), "BE185D",
                         relative(locale, f"projects/inventory-crud-api/README{SUFFIX[locale]}.md")),
            shield_badge("SDD Specifications", "SDD", "Specifications", "BE185D",
                         relative(locale, f"docs/specs/project-foundation/specification{SUFFIX[locale]}.md")),
            shield_badge(f"Reference entries {references}", "Reference entries", str(references), "BE185D",
                         relative(locale, f"reference/path-operation-parameters/README{SUFFIX[locale]}.md")),
        ),
    )
    technical = []
    for index, (title, badges) in enumerate(zip(text["groups"], groups)):
        if index:
            technical += ["", "<hr />", ""]
        technical += group(title, badges)
    snapshot = text["snapshot"].format(run=run, tree=TREE, main=MAIN, tests=tests, unit=UNIT_TESTS,
                                        runtime=RUNTIME_TESTS, year=DAY[0], month=DAY[1], day=DAY[2])
    return "\n".join((
        "# FastAPI Study Guide", "", nav, "", '<div align="center">', "",
        f"### {text['slogan']}", "",
        image(relative(locale, assets + "banner.png"), text["banner"], 'width="100%"'), "",
        f'<p align="center"><strong>{text["choose"]}</strong><br/><sub>{text["available"]}</sub></p>',
        '<p align="center">', *languages, "</p>", "",
        "<!-- learning-hub:start -->",
        f'<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>{text["slogan"]}</sub></p>',
        '<p align="center">' + link(hub_link, image(
            relative(locale, f"{assets}badge-{locale.lower()}.svg"), text["explore"], BADGE_SIZE)) + "</p>",
        '<p align="center">', *guides, "</p>",
        '<p align="center">' + link(relative(
            locale, f"docs/specs/learning-hub-foundation/related-guides{SUFFIX[locale]}.md"), text["related"]) + "</p>",
        "<!-- learning-hub:end -->", "",
        f'<p align="center"><sub>{text["creator"]}</sub></p>',
        '<p align="center">', *creators, "</p>", "",
        "<hr />", "",
        "<!-- technical-badges:start -->", *technical, "",
        f"<sub>{snapshot}</sub>",
        "<!-- technical-badges:end -->", "",
        "</div>",
    ))


def curriculum(root, locale):
    """The centered roadmap table and the inventory totals line."""
    manifest = load(root, "curriculum/manifest.json")
    columns = LABELS[locale]["table"]
    modules = manifest["modules"]
    rows = []
    for module in modules:
        first = module["entries"][0]
        rows.append(
            f'  <tr><td>{module["id"]}</td><td>{escape(module["titles"][locale])}</td>'
            f'<td>{link(relative(locale, first["localizedPaths"][locale]), escape(first["titles"][locale]))}</td>'
            f'<td align="right">{len(module["entries"])}</td></tr>'
        )
    published = [e for module in modules for e in module["entries"] if e["status"] == "published"]
    totals = (
        len(modules), len(published), sum(e["type"] == "project" for e in published),
        *(len(load(root, path)[key]) for path, key in RECORDS),
    )
    head = "".join(f'<th scope="col">{column}</th>' for column in columns)
    return "\n".join((
        '<table align="center">', f"<thead><tr>{head}</tr></thead>", "<tbody>", *rows, "</tbody>",
        "</table>", "",
        " · ".join(f"{label}: {total}" for label, total in zip(LABELS[locale]["totals"], totals)),
    ))


def index(root, locale):
    """The page with every published entry, in the order of study."""
    (title, intro), levels = LABELS[locale]["index"], LABELS[locale]["levels"]
    here = posixpath.dirname(INDEXES[locale])
    nav = " · ".join(f"[{name}]({posixpath.basename(path)})"
                     for (name, _), path in zip(LANGUAGES, INDEXES.values()))
    parts = [f"# {title}", nav, intro % posixpath.relpath(READMES[locale], here)]
    for module in load(root, "curriculum/manifest.json")["modules"]:
        parts.append(f"## {module['id']} · {module['titles'][locale]}")
        rows = []
        for number, entry in enumerate((e for e in module["entries"] if e["status"] == "published"), 1):
            level = (" · " + levels[SENIORITY.index(entry["recommendedSeniority"])]
                     if entry["type"] == "project" else "")
            target = posixpath.relpath(entry["localizedPaths"][locale], here)
            rows.append(f"{number}. [{entry['titles'][locale]}]({target}){level}")
        parts.append("\n".join(rows))
    return "\n\n".join(parts) + "\n"


def html_lines(path, text, root=None):
    """Line numbers of the exact generated header and roadmap, the only HTML a README may hold."""
    for locale, name in READMES.items():
        if path != name:
            continue
        expected, lines = header(locale), set()
        if text.startswith(expected + "\n\n"):
            lines.update(range(1, expected.count("\n") + 2))
        table = curriculum(Path(root) if root else ROOT, locale)
        if text.count(table) == 1:
            first = text[:text.index(table)].count("\n") + 1
            lines.update(range(first, first + table.count("\n") + 1))
        return lines
    return set()


def allowed_urls(path):
    """Allowed presentation URLs for this README only."""
    for locale, name in READMES.items():
        if path == name:
            return set(HTTPS.findall(header(locale)))
    return set()


def check_readme(root, locale, text):
    name = READMES[locale]
    expected = header(locale)
    errors = []
    if not text.startswith(expected + "\n\n"):
        errors.append(f"{name}: presentation header differs")
    found_urls, expected_urls = HTTPS.findall(text), HTTPS.findall(expected)
    for url in sorted(set(expected_urls)):
        if found_urls.count(url) != expected_urls.count(url):
            errors.append(f"{name}: presentation URL count differs for {url}")
    current_badge = relative(locale, f"docs/assets/learning-hub/study-fastapi-{locale.lower()}.svg")
    if targets(text).count(current_badge) != 1:
        errors.append(f"{name}: current guide badge must appear once")
    roadmap = curriculum(root, locale)
    if text.count(roadmap) != 1:
        errors.append(f"{name}: roadmap titles, links or counts differ")
    for target in targets(text):
        if target.startswith("https://"):
            continue
        if not safe_target(root, root / name, target):
            errors.append(f"{name}: invalid local presentation reference {target}")
    return errors


def check_index(root, locale):
    name = INDEXES[locale]
    path = Path(root) / name
    if not path.is_file() or path.read_text(encoding="utf-8") != index(root, locale):
        return [f"{name}: differs from the manifest"]
    return []


def write(root):
    """Write the generated parts; the text between them stays as it is."""
    for locale, name in READMES.items():
        path = Path(root) / name
        body = path.read_text(encoding="utf-8").split("\n\n</div>\n\n", 1)[1]
        table = re.compile(r'<table align="center">.*?</table>\n\n[^\n]*', re.S)
        body, count = table.subn(lambda match: curriculum(root, locale), body)
        if count != 1:
            raise ValueError(f"{name}: expected one roadmap table")
        path.write_text(header(locale) + "\n\n" + body, encoding="utf-8", newline="\n")
        (Path(root) / INDEXES[locale]).write_text(index(root, locale), encoding="utf-8", newline="\n")


def main(arguments=()):
    if list(arguments) == ["--write"]:
        write(ROOT)
    elif arguments:
        print("usage: python -m scripts.presentation [--write]", file=sys.stderr)
        return 2
    errors = []
    for locale, path in READMES.items():
        errors.extend(check_readme(ROOT, locale, (ROOT / path).read_text(encoding="utf-8")))
        errors.extend(check_index(ROOT, locale))
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Repository presentation: {len(READMES)} README files and {len(INDEXES)} indexes; {len(errors)} errors.")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
