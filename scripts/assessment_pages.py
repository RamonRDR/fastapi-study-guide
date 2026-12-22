"""Quiz and challenge pages, generated from quizzes/bank.json and challenges/catalog.json.

The two catalogs are the only source of the questions, answers, tasks and fixed
cases. Uses only the standard library.

    python -m scripts.assessment_pages          check that the pages match the catalogs
    python -m scripts.assessment_pages --write  write the pages again
"""
import json
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUIZZES = "quizzes/bank.json"
CHALLENGES = "challenges/catalog.json"
MANIFEST = "curriculum/manifest.json"
LOCALES = ("en", "pt-BR", "es")
LEVELS = {"junior": "junior", "mid-level": "mid", "senior": "senior"}
DIFFICULTIES = {"foundational": ("Foundational", "Fundamental", "Fundamental"),
                "intermediate": ("Intermediate", "Intermediária", "Intermedia"),
                "advanced": ("Advanced", "Avançada", "Avanzada")}
LETTERS = "ABCD"
QUESTIONS_PER_LEVEL, CHALLENGES_PER_LEVEL = 12, 4
QUIZ_ID = re.compile(r"quiz\.[a-z][a-z0-9-]*")
CHALLENGE_ID = re.compile(r"challenge\.[a-z][a-z0-9-]*")
SWITCH = "[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)"
QUESTION_FIELDS = {"id", "level", "difficulty", "lesson", "question", "options", "answer", "explanation"}
CHALLENGE_FIELDS = {"id", "level", "difficulty", "lesson", "titles", "task", "requirements", "scenarios"}
TEXTS = {
    "en": {
        "home": "README.md", "guide": "Guide", "previous": "Previous", "next": "Next", "navigation": "Navigation",
        "objective": "Objective", "how": "How to answer", "question": "Question", "answers": "Answers",
        "difficulty": "Difficulty", "lesson": "Lesson", "work": "How to work", "tasks": "Requirements",
        "check": "Check your solution:", "solution": "Compare with a solution", "results": "What is checked",
        "quiz": "Each question has one right answer. In every code block, `app` is a FastAPI application and the imports "
                "were left out. Write one letter for each question, from 1 to 12, and check them in the root of the "
                "repository. The program only compares letters: it uses the standard library and saves nothing. The "
                "explanations are at the end of the page.",
        "grade": "Type your 12 letters in the place of the example:",
        "challenge": "Each folder has `start.py`, where you work, and `solution.py`. Your code extends the application of "
                     "the Inventory Service, so its products and error format are already there. Work in the root of the "
                     "repository, with the environment of the lesson about the Python environment. The checker loads your "
                     "file, makes fixed requests with `TestClient` and shows what is different. Data in memory starts again "
                     "in each scenario.",
        "checked": "The fixed cases in `challenges/catalog.json` compare the status, the headers named in the requirements "
                   "and the JSON body. For errors, they compare the status and the format `application/problem+json`; the "
                   "text of the error is your choice. There is more than one right solution."},
    "pt-BR": {
        "home": "docs/localized/README.pt-BR.md", "guide": "Guia", "previous": "Anterior", "next": "Próxima",
        "navigation": "Navegação", "objective": "Objetivo", "how": "Como responder", "question": "Questão",
        "answers": "Respostas", "difficulty": "Dificuldade", "lesson": "Lição", "work": "Como trabalhar",
        "tasks": "Requisitos", "check": "Confira a sua solução:", "solution": "Compare com uma solução",
        "results": "O que é conferido",
        "quiz": "Cada questão tem uma resposta certa. Em todo bloco de código, `app` é uma aplicação FastAPI, e os imports "
                "ficaram de fora. Escreva uma letra para cada questão, da 1 à 12, e confira-as na raiz do repositório. O "
                "programa só compara letras: ele usa a biblioteca padrão e não salva nada. As explicações ficam no fim da "
                "página.",
        "grade": "Digite as suas 12 letras no lugar do exemplo:",
        "challenge": "Cada pasta tem `start.py`, onde você trabalha, e `solution.py`. O seu código estende a aplicação do "
                     "Inventory Service, então os produtos e o formato de erro dele já estão lá. Trabalhe na raiz do "
                     "repositório, com o ambiente da lição sobre o ambiente Python. O verificador carrega o seu arquivo, "
                     "faz requisições fixas com `TestClient` e mostra o que está diferente. Os dados em memória recomeçam "
                     "em cada cenário.",
        "checked": "Os casos fixos em `challenges/catalog.json` comparam o status, os headers citados nos requisitos e o "
                   "corpo JSON. Nos erros, eles comparam o status e o formato `application/problem+json`; o texto do erro é "
                   "escolha sua. Há mais de uma solução certa."},
    "es": {
        "home": "docs/localized/README.es.md", "guide": "Guía", "previous": "Anterior", "next": "Siguiente",
        "navigation": "Navegación", "objective": "Objetivo", "how": "Cómo responder", "question": "Pregunta",
        "answers": "Respuestas", "difficulty": "Dificultad", "lesson": "Lección", "work": "Cómo trabajar",
        "tasks": "Requisitos", "check": "Comprueba tu solución:", "solution": "Compara con una solución",
        "results": "Qué se comprueba",
        "quiz": "Cada pregunta tiene una respuesta correcta. En cada bloque de código, `app` es una aplicación FastAPI, y "
                "los imports se omitieron. Escribe una letra para cada pregunta, de la 1 a la 12, y compruébalas en la raíz "
                "del repositorio. El programa solo compara letras: usa la biblioteca estándar y no guarda nada. Las "
                "explicaciones están al final de la página.",
        "grade": "Escribe tus 12 letras en el lugar del ejemplo:",
        "challenge": "Cada carpeta tiene `start.py`, donde trabajas, y `solution.py`. Tu código extiende la aplicación del "
                     "Inventory Service, así que sus productos y su formato de error ya están ahí. Trabaja en la raíz del "
                     "repositorio, con el entorno de la lección sobre el entorno de Python. El verificador carga tu archivo, "
                     "hace solicitudes fijas con `TestClient` y muestra lo que es diferente. Los datos en memoria empiezan "
                     "de nuevo en cada escenario.",
        "checked": "Los casos fijos de `challenges/catalog.json` comparan el estado, los headers citados en los requisitos y "
                   "el cuerpo JSON. En los errores, comparan el estado y el formato `application/problem+json`; el texto del "
                   "error es tu elección. Hay más de una solución correcta."},
}


def read(root, name):
    return json.loads((root / name).read_text(encoding="utf-8"))


def localized(value):
    return isinstance(value, dict) and tuple(value) == LOCALES and \
        all(isinstance(text, str) and text.strip() == text != "" for text in value.values())


def check_common(record, pattern, lessons):
    key = record.get("id", "")
    if not pattern.fullmatch(key):
        raise ValueError("invalid ID: " + repr(key))
    if record.get("level") not in LEVELS or record.get("difficulty") not in DIFFICULTIES:
        raise ValueError(key + ": invalid level or difficulty")
    lesson = lessons.get(record.get("lesson"))
    if lesson is None or lesson["type"] != "lesson" or lesson["status"] != "published":
        raise ValueError(key + ": the lesson is not published")


def check_inventory(records, per_level):
    if len({record["id"] for record in records}) != len(records):
        raise ValueError("duplicate ID")
    if [record["level"] for record in records] != [level for level in LEVELS for _ in range(per_level)]:
        raise ValueError("the number or the order of the levels is not the approved one")


def check_quizzes(questions, lessons):
    for record in questions:
        check_common(record, QUIZ_ID, lessons)
        key = record["id"]
        if set(record) - {"code", "setup", "check"} != QUESTION_FIELDS:
            raise ValueError(key + ": unexpected fields")
        if not localized(record["question"]) or not localized(record["explanation"]):
            raise ValueError(key + ": empty text or missing locale")
        options = record["options"]
        if len(options) != len(LETTERS) or not all(localized(option) for option in options) or \
                any(len({option[locale] for option in options}) != len(LETTERS) for locale in LOCALES):
            raise ValueError(key + ": four different options are required")
        if len(record["answer"]) != 1 or record["answer"] not in LETTERS:
            raise ValueError(key + ": invalid answer")
    check_inventory(questions, QUESTIONS_PER_LEVEL)
    return questions


def check_challenges(challenges, lessons):
    for record in challenges:
        check_common(record, CHALLENGE_ID, lessons)
        key = record["id"]
        if set(record) - {"environment"} != CHALLENGE_FIELDS:
            raise ValueError(key + ": unexpected fields")
        if not all(localized(text) for text in (record["titles"], record["task"], *record["requirements"])) or \
                not record["requirements"]:
            raise ValueError(key + ": empty text or missing locale")
        names = [scenario["name"] for scenario in record["scenarios"]]
        if len(names) < 2 or len(set(names)) != len(names) or not all(s["steps"] for s in record["scenarios"]):
            raise ValueError(key + ": invalid scenarios")
        for step in (step for scenario in record["scenarios"] for step in scenario["steps"]):
            if set(step) != {"request", "expected"} or "status" not in step["expected"] or \
                    not {"method", "path"} <= set(step["request"]) <= {"method", "path", "headers", "json", "content"} or \
                    set(step["expected"]) - {"status", "headers", "json", "jsonAt", "text"}:
                raise ValueError(key + ": invalid step")
    check_inventory(challenges, CHALLENGES_PER_LEVEL)
    return challenges


def load(root=ROOT):
    known = {entry["id"]: entry for module in read(root, MANIFEST)["modules"] for entry in module["entries"]}
    return (check_quizzes(read(root, QUIZZES)["questions"], known),
            check_challenges(read(root, CHALLENGES)["challenges"], known), known)


def slug(record):
    return record["id"].split(".", 1)[1]


def fence(language, lines):
    return "\n".join(["```" + language, *lines, "```"])


class Page:
    def __init__(self, entry, locale, known):
        self.entry, self.locale, self.known, self.texts = entry, locale, known, TEXTS[locale]
        self.folder = posixpath.dirname(entry["localizedPaths"][locale])
        self.parts = ["# " + entry["titles"][locale], SWITCH, "## " + self.texts["objective"],
                      entry["objectives"][locale][0]]

    def link(self, entry, prefix=""):
        target = posixpath.relpath(entry["localizedPaths"][self.locale], self.folder)
        return "[%s%s](%s)" % (prefix, entry["titles"][self.locale], target)

    def facts(self, record):
        difficulty = DIFFICULTIES[record["difficulty"]][LOCALES.index(self.locale)]
        return "%s: %s · %s: %s" % (self.texts["difficulty"], difficulty, self.texts["lesson"],
                                    self.link(self.known[record["lesson"]]))

    def finish(self):
        order = [entry for entry in self.known.values() if entry["moduleId"] == "M12" and entry["status"] == "published"]
        links = ["[%s](%s)" % (self.texts["guide"], posixpath.relpath(self.texts["home"], self.folder))]
        if self.entry in order:
            position = order.index(self.entry)
            links += [self.link(entry, self.texts["previous"] + ": ") for entry in order[max(position - 1, 0):position]]
            links += [self.link(entry, self.texts["next"] + ": ") for entry in order[position + 1:position + 2]]
        return "\n\n".join([*self.parts, "## " + self.texts["navigation"], " · ".join(links)]) + "\n"


def render_quiz(level, locale, questions, known):
    page = Page(known["m12.quiz-" + LEVELS[level]], locale, known)
    texts, chosen = page.texts, [record for record in questions if record["level"] == level]
    page.parts += ["## " + texts["how"], texts["quiz"], texts["grade"],
                   fence("bash", ["python -m scripts.quiz %s ABCDABCDABCD" % LEVELS[level]])]
    for number, record in enumerate(chosen, 1):
        page.parts += ["## %s %d" % (texts["question"], number), record["question"][locale]]
        if "code" in record:
            page.parts.append(fence("python", record["code"]))
        page.parts.append("\n".join("- **%s.** %s" % pair for pair in
                                    zip(LETTERS, (option[locale] for option in record["options"]))))
    page.parts.append("## " + texts["answers"])
    for number, record in enumerate(chosen, 1):
        page.parts.append("**%d. %s** · %s\n\n%s" % (number, record["answer"], record["explanation"][locale], page.facts(record)))
    return page.finish()


def render_challenges(locale, challenges, known):
    page = Page(known["m12.challenges"], locale, known)
    texts = page.texts
    page.parts += ["## " + texts["work"], texts["challenge"], "## " + texts["results"], texts["checked"]]
    names = {level: known["m12.quiz-" + short]["recommendedSeniority"].capitalize() for level, short in LEVELS.items()}
    for number, record in enumerate(challenges, 1):
        page.parts += ["## %d. %s" % (number, record["titles"][locale]), names[record["level"]] + " · " + page.facts(record),
                       record["task"][locale], texts["tasks"] + ":",
                       "\n".join("- " + text[locale] for text in record["requirements"]), texts["check"],
                       fence("bash", ["python -m scripts.challenge " + slug(record)]),
                       "[start.py](%s/start.py) · [%s](%s/solution.py)" % (slug(record), texts["solution"], slug(record))]
    return page.finish()


def pages(root=ROOT):
    questions, challenges, known = load(root)
    result = {}
    for locale in LOCALES:
        for level, short in LEVELS.items():
            result[known["m12.quiz-" + short]["localizedPaths"][locale]] = render_quiz(level, locale, questions, known)
        result[known["m12.challenges"]["localizedPaths"][locale]] = render_challenges(locale, challenges, known)
    return result


def outdated(root=ROOT):
    return [path for path, text in pages(root).items()
            if not (root / path).is_file() or (root / path).read_bytes().decode("utf-8").replace("\r\n", "\n") != text]


if __name__ == "__main__":
    if sys.argv[1:] == ["--write"]:
        for name, content in pages().items():
            (ROOT / name).parent.mkdir(parents=True, exist_ok=True)
            (ROOT / name).write_text(content, encoding="utf-8", newline="\n")
    elif sys.argv[1:]:
        raise SystemExit("usage: python -m scripts.assessment_pages [--write]")
    different = outdated()
    for name in different:
        print("does not match the catalog: " + name, file=sys.stderr)
    print("Assessment pages: %d files; %d errors." % (len(pages()), len(different)))
    raise SystemExit(bool(different))
