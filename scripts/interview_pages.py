"""Interview pages, generated from interviews/questions/bank.json and interviews/mocks/catalog.json.

The two files are the only source of the questions, sample answers, mocks and
rubrics. The rubrics are for people: nothing here grades an answer. Uses only
the standard library.

    python -m scripts.interview_pages          check that the pages match the catalogs
    python -m scripts.interview_pages --write  write the pages again
"""
import re
import sys

from scripts.assessment_pages import LEVELS, LOCALES, MANIFEST, ROOT, Page, check_common, check_inventory, fence, localized, read

QUESTIONS = "interviews/questions/bank.json"
MOCKS = "interviews/mocks/catalog.json"
QUESTIONS_PER_LEVEL, CRITERIA, ANSWER_TEXTS = 8, 3, 8
POINTS = 2
MINUTES = {"junior": 30, "mid-level": 45, "senior": 60}
PARTS = ("introduction", "questions", "review", "design", "closing")
QUESTION_ID = re.compile(r"question\.[a-z][a-z0-9-]*")
QUESTION_FIELDS = {"id", "level", "difficulty", "lesson", "question", "answer", "criteria", "followUp"}
PART_FIELDS = {"kind", "minutes", "title", "task", "criteria"}
EXTRA_FIELDS = {"questions": {"questions"}, "review": {"code", "check"}}
LEVEL_NAMES = {"junior": "Junior", "mid-level": "Mid-level", "senior": "Senior"}
TEXTS = {
    "en": {
        "how": "How to practice",
        "practice": "Choose a level and answer aloud, without reading the sample answer. Two or three minutes for each "
                    "question are enough. Record yourself or ask another person to listen. Only after that, read the "
                    "answer below, evaluate what you said, and answer the follow-up question. The sample answer is one "
                    "good answer, not a text to memorize: use your own words and your own examples.",
        "rubric": "Rubric",
        "scale": "Each question has three criteria. Give points to each one:\n\n"
                 "- **0**: you did not mention it, or it was wrong.\n"
                 "- **1**: you mentioned it, without a reason or an example.\n"
                 "- **2**: you explained it with a reason or an example.\n\n"
                 "The maximum is 6 points for a question and 48 for a level. With 0 to 2 points, study the lesson again. "
                 "With 3 or 4, practice the missing criterion. With 5 or 6, go to the follow-up question or to the next "
                 "level. A person gives the points: no program and no AI evaluates the answers, and the total does not "
                 "predict the result of a real interview.",
        "questions": "Questions", "answers": "Answers and rubrics", "follow": "Follow-up", "sample": "Sample answer",
        "criteria": "Criteria"},
    "pt-BR": {
        "how": "Como praticar",
        "practice": "Escolha um nível e responda em voz alta, sem ler a resposta de exemplo. Dois ou três minutos por "
                    "pergunta bastam. Grave a sua resposta ou peça para outra pessoa ouvir. Só então leia a resposta "
                    "abaixo, avalie o que você disse e responda a pergunta de continuação. A resposta de exemplo é uma "
                    "boa resposta, não um texto para decorar: use as suas palavras e os seus exemplos.",
        "rubric": "Rubrica",
        "scale": "Cada pergunta tem três critérios. Dê pontos a cada um:\n\n"
                 "- **0**: você não citou, ou estava errado.\n"
                 "- **1**: você citou, sem um motivo ou um exemplo.\n"
                 "- **2**: você explicou com um motivo ou um exemplo.\n\n"
                 "O máximo é de 6 pontos por pergunta e 48 por nível. Com 0 a 2 pontos, estude a lição de novo. Com 3 ou 4, "
                 "pratique o critério que faltou. Com 5 ou 6, passe para a pergunta de continuação ou para o próximo nível. "
                 "Quem dá os pontos é uma pessoa: nenhum programa e nenhuma IA avalia as respostas, e o total não prevê o "
                 "resultado de uma entrevista real.",
        "questions": "Perguntas", "answers": "Respostas e rubricas", "follow": "Continuação", "sample": "Resposta de exemplo",
        "criteria": "Critérios"},
    "es": {
        "how": "Cómo practicar",
        "practice": "Elige un nivel y responde en voz alta, sin leer la respuesta de ejemplo. Bastan dos o tres minutos por "
                    "pregunta. Graba tu respuesta o pide a otra persona que escuche. Solo entonces lee la respuesta de "
                    "abajo, evalúa lo que dijiste y responde la pregunta de seguimiento. La respuesta de ejemplo es "
                    "una buena respuesta, no un texto para memorizar: usa tus palabras y tus ejemplos.",
        "rubric": "Rúbrica",
        "scale": "Cada pregunta tiene tres criterios. Da puntos a cada uno:\n\n"
                 "- **0**: no lo mencionaste, o era incorrecto.\n"
                 "- **1**: lo mencionaste, sin un motivo o un ejemplo.\n"
                 "- **2**: lo explicaste con un motivo o un ejemplo.\n\n"
                 "El máximo es de 6 puntos por pregunta y 48 por nivel. Con 0 a 2 puntos, estudia la lección otra vez. Con 3 "
                 "o 4, practica el criterio que faltó. Con 5 o 6, pasa a la pregunta de seguimiento o al siguiente nivel. Los "
                 "puntos los da una persona: ningún programa y ninguna IA evalúa las respuestas, y el total no predice el "
                 "resultado de una entrevista real.",
        "questions": "Preguntas", "answers": "Respuestas y rúbricas", "follow": "Seguimiento", "sample": "Respuesta de ejemplo",
        "criteria": "Criterios"},
}


MOCK_TEXTS = {
    "en": {
        "how": "How to do the interview",
        "work": "One person is the interviewer and the other is the candidate. The interviewer opens this page and shares only "
                "the task and the code of each part, never the section for the interviewer. Use a clock and stop each part at "
                "its time, even if it is not complete. Alone, record yourself and read the last section only at the end.",
        "plan": "Schedule", "part": "Part", "time": "Minutes", "points": "Points", "total": "Total",
        "private": "For the interviewer: criteria",
        "score": "Give each criterion 0 points when it did not appear, 1 when it appeared after help or without a reason, and "
                 "2 when the candidate explained it alone. For the technical questions, use the three criteria of each one, "
                 "in the linked page.",
        "result": "Evaluation",
        "reading": "Add the points and write one thing that went well and one to practice. With less than half of the points, "
                   "study the lessons of the weakest part. Between half and 80%%, repeat the interview in some days, with "
                   "another person. Above 80%%, try the next level or a new topic. The maximum here is %d points. People give "
                   "the points: no program and no AI evaluates the interview, and the total does not predict the result of a "
                   "real one."},
    "pt-BR": {
        "how": "Como fazer a entrevista",
        "work": "Uma pessoa entrevista e a outra é candidata. Quem entrevista abre esta página e compartilha só a tarefa e o "
                "código de cada parte, nunca a seção para quem entrevista. Use um relógio e pare cada parte no seu tempo, mesmo "
                "que não esteja completa. Se praticar sem outra pessoa, grave a si mesmo e leia a última seção só no fim.",
        "plan": "Cronograma", "part": "Parte", "time": "Minutos", "points": "Pontos", "total": "Total",
        "private": "Para quem entrevista: critérios",
        "score": "Dê a cada critério 0 ponto quando ele não apareceu, 1 quando apareceu com ajuda ou sem um motivo, e 2 quando "
                 "a pessoa candidata o explicou sem ajuda. Nas perguntas técnicas, use os três critérios de cada uma, na página "
                 "indicada.",
        "result": "Avaliação",
        "reading": "Some os pontos e escreva uma coisa que foi bem e uma para praticar. Com menos da metade dos pontos, estude "
                   "as lições da parte mais fraca. Entre a metade e 80%%, repita a entrevista em alguns dias, com outra pessoa. "
                   "Acima de 80%%, tente o próximo nível ou um tema novo. O máximo aqui é de %d pontos. Quem dá os pontos são "
                   "pessoas: nenhum programa e nenhuma IA avalia a entrevista, e o total não prevê o resultado de uma real."},
    "es": {
        "how": "Cómo hacer la entrevista",
        "work": "Una persona entrevista y la otra es candidata. Quien entrevista abre esta página y comparte solo la tarea y el "
                "código de cada parte, nunca la sección para quien entrevista. Usa un reloj y detén cada parte en su tiempo, "
                "aunque no esté completa. Si practicas sin otra persona, grábate y lee la última sección solo al final.",
        "plan": "Cronograma", "part": "Parte", "time": "Minutos", "points": "Puntos", "total": "Total",
        "private": "Para quien entrevista: criterios",
        "score": "Da a cada criterio 0 puntos cuando no apareció, 1 cuando apareció con ayuda o sin un motivo, y 2 cuando la "
                 "persona candidata lo explicó sin ayuda. En las preguntas técnicas, usa los tres criterios de cada una, en la "
                 "página indicada.",
        "result": "Evaluación",
        "reading": "Suma los puntos y escribe una cosa que salió bien y una para practicar. Con menos de la mitad de los puntos, "
                   "estudia las lecciones de la parte más débil. Entre la mitad y el 80%%, repite la entrevista en unos días, "
                   "con otra persona. Por encima del 80%%, prueba el siguiente nivel o un tema nuevo. El máximo aquí es de %d "
                   "puntos. Los puntos los dan personas: ningún programa y ninguna IA evalúa la entrevista, y el total no "
                   "predice el resultado de una real."},
}

# Only in the pages when the parts have sample answers, so that the pages of release 1.0.0, which the Learning Hub
# consumer generates again, stay equal to the published ones.
ANSWER_NOTES = {
    "en": "Each sample answer is one good answer, not the only one. Give the points by the criteria, and accept another "
          "solution with a good reason. The stories and the numbers are examples: the candidate tells their own.",
    "pt-BR": "Cada resposta de exemplo é uma boa resposta, não a única. Dê os pontos pelos critérios, e aceite outra solução "
             "com um bom motivo. As histórias e os números são exemplos: a pessoa candidata conta os seus.",
    "es": "Cada respuesta de ejemplo es una buena respuesta, no la única. Da los puntos por los criterios, y acepta otra "
          "solución con un buen motivo. Las historias y los números son ejemplos: la persona candidata cuenta los suyos.",
}


def check_questions(questions, known):
    for record in questions:
        check_common(record, QUESTION_ID, known)
        key = record["id"]
        if set(record) != QUESTION_FIELDS:
            raise ValueError(key + ": unexpected fields")
        if len(record["criteria"]) != CRITERIA or not all(
                localized(text) for text in (record["question"], record["answer"], record["followUp"], *record["criteria"])):
            raise ValueError(key + ": empty text, missing locale or wrong number of criteria")
    check_inventory(questions, QUESTIONS_PER_LEVEL)
    return questions


def check_mocks(mocks, questions):
    levels = {record["id"]: record["level"] for record in questions}
    if [(mock["id"], mock["level"]) for mock in mocks] != [("mock." + short, level) for level, short in LEVELS.items()]:
        raise ValueError("the mocks are not the approved ones")
    for mock in mocks:
        key = mock["id"]
        if set(mock) != {"id", "level", "minutes", "parts"} or tuple(part["kind"] for part in mock["parts"]) != PARTS:
            raise ValueError(key + ": unexpected fields or parts")
        if mock["minutes"] != MINUTES[mock["level"]] or sum(part["minutes"] for part in mock["parts"]) != mock["minutes"] or \
                any(part["minutes"] < 1 for part in mock["parts"]):
            raise ValueError(key + ": the time is not the approved one")
        for part in mock["parts"]:
            if set(part) - {"setup", "answer"} != PART_FIELDS | EXTRA_FIELDS.get(part["kind"], set()):
                raise ValueError(key + ": unexpected fields in " + part["kind"])
            if not all(localized(text) for text in (part["title"], part["task"], *part["criteria"])):
                raise ValueError(key + ": empty text or missing locale")
            if bool(part["criteria"]) == (part["kind"] == "questions"):
                raise ValueError(key + ": criteria in the wrong part")
            # Optional here because release 1.0.0 has no sample answers; the tests require them in this catalog.
            if "answer" in part and (part["kind"] == "questions" or not isinstance(part["answer"], list) or
                                     not 1 <= len(part["answer"]) <= ANSWER_TEXTS or
                                     not all(localized(text) for text in part["answer"])):
                raise ValueError(key + ": invalid sample answer in " + part["kind"])
            chosen = part.get("questions", [])
            if len(set(chosen)) != len(chosen) or any(levels.get(name) != mock["level"] for name in chosen):
                raise ValueError(key + ": repeated question or question of another level")
    return mocks


def points(part):
    return POINTS * (len(part["criteria"]) + CRITERIA * len(part.get("questions", [])))


def load(root=ROOT):
    known = {entry["id"]: entry for module in read(root, MANIFEST)["modules"] for entry in module["entries"]}
    questions = check_questions(read(root, QUESTIONS)["questions"], known)
    return questions, check_mocks(read(root, MOCKS)["mocks"], questions), known


def render_questions(locale, questions, known):
    page, texts = Page(known["m12.technical-questions"], locale, known), TEXTS[locale]
    numbered = list(enumerate(questions, 1))
    page.parts += ["## " + texts["how"], texts["practice"], "## " + texts["rubric"], texts["scale"], "## " + texts["questions"]]
    for level in LEVELS:
        page.parts.append("### " + LEVEL_NAMES[level])
        page.parts.append("\n".join("%d. %s" % (number, record["question"][locale])
                                    for number, record in numbered if record["level"] == level))
    page.parts.append("## " + texts["answers"])
    for number, record in numbered:
        page.parts += ["### %d. %s" % (number, record["question"][locale]),
                       LEVEL_NAMES[record["level"]] + " · " + page.facts(record),
                       "**%s:** %s" % (texts["sample"], record["answer"][locale]),
                       "**%s:**" % texts["criteria"],
                       "\n".join("- " + text[locale] for text in record["criteria"]),
                       "**%s:** %s" % (texts["follow"], record["followUp"][locale])]
    return page.finish()


def render_mock(mock, locale, questions, known):
    page, texts = Page(known["m12.mock-" + LEVELS[mock["level"]]], locale, known), MOCK_TEXTS[locale]
    numbers = {record["id"]: number for number, record in enumerate(questions, 1)}
    wording = {record["id"]: record["question"][locale] for record in questions}
    rows = [(part["title"][locale], part["minutes"], points(part)) for part in mock["parts"]]
    rows.append((texts["total"], mock["minutes"], sum(row[2] for row in rows)))
    page.parts += ["## " + texts["how"], texts["work"], "## " + texts["plan"],
                   "\n".join(["| %s | %s | %s |" % (texts["part"], texts["time"], texts["points"]), "| --- | --- | --- |",
                              *("| %s | %d | %d |" % row for row in rows)])]
    for number, part in enumerate(mock["parts"], 1):
        page.parts += ["## %d. %s" % (number, part["title"][locale]), part["task"][locale]]
        if "questions" in part:
            page.parts.append("\n".join("- %d. %s" % (numbers[name], wording[name]) for name in part["questions"]))
            page.parts.append(page.link(known["m12.technical-questions"]))
        if "code" in part:
            page.parts.append(fence("python", part["code"]))
    page.parts += ["## " + texts["private"], texts["score"]]
    if any("answer" in part for part in mock["parts"]):
        page.parts.append(ANSWER_NOTES[locale])
    for number, part in enumerate(mock["parts"], 1):
        if part["criteria"]:
            page.parts += ["### %d. %s" % (number, part["title"][locale]),
                           "\n".join("- " + text[locale] for text in part["criteria"])]
        if "answer" in part:
            page.parts += ["**%s:**" % TEXTS[locale]["sample"],
                           "\n".join("- " + text[locale] for text in part["answer"])]
    page.parts += ["## " + texts["result"], texts["reading"] % rows[-1][2]]
    return page.finish()


def pages(root=ROOT):
    questions, mocks, known = load(root)
    result = {known["m12.technical-questions"]["localizedPaths"][locale]: render_questions(locale, questions, known)
              for locale in LOCALES}
    for mock in mocks:
        paths = known["m12.mock-" + LEVELS[mock["level"]]]["localizedPaths"]
        result.update({paths[locale]: render_mock(mock, locale, questions, known) for locale in LOCALES})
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
        raise SystemExit("usage: python -m scripts.interview_pages [--write]")
    different = outdated()
    for name in different:
        print("does not match the catalog: " + name, file=sys.stderr)
    print("Interview pages: %d files; %d errors." % (len(pages()), len(different)))
    raise SystemExit(bool(different))
