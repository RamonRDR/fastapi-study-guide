"""Interview pages, generated from interviews/questions/bank.json.

The bank is the only source of the questions, sample answers and rubrics. The
rubric is for people: nothing here grades an answer. Uses only the standard
library.

    python -m scripts.interview_pages          check that the pages match the bank
    python -m scripts.interview_pages --write  write the pages again
"""
import re
import sys

from scripts.assessment_pages import LEVELS, LOCALES, MANIFEST, ROOT, Page, check_common, check_inventory, localized, read

QUESTIONS = "interviews/questions/bank.json"
QUESTIONS_PER_LEVEL, CRITERIA = 8, 3
QUESTION_ID = re.compile(r"question\.[a-z][a-z0-9-]*")
QUESTION_FIELDS = {"id", "level", "difficulty", "lesson", "question", "answer", "criteria", "followUp"}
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


def load(root=ROOT):
    known = {entry["id"]: entry for module in read(root, MANIFEST)["modules"] for entry in module["entries"]}
    return check_questions(read(root, QUESTIONS)["questions"], known), known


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


def pages(root=ROOT):
    questions, known = load(root)
    paths = known["m12.technical-questions"]["localizedPaths"]
    return {paths[locale]: render_questions(locale, questions, known) for locale in LOCALES}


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
        print("does not match the bank: " + name, file=sys.stderr)
    print("Interview pages: %d files; %d errors." % (len(pages()), len(different)))
    raise SystemExit(bool(different))
