"""Check the answers of a quiz. Uses only the standard library and saves nothing.

    python -m scripts.quiz junior ABCDABCDABCD
"""
import sys

from scripts.assessment_pages import LETTERS, LEVELS, QUESTIONS_PER_LEVEL, load


def grade(level, answers, questions):
    """Return the number of right answers and the questions to review."""
    chosen = [record for record in questions if LEVELS[record["level"]] == level]
    answers = answers.upper()
    if len(answers) != QUESTIONS_PER_LEVEL or set(answers) - set(LETTERS):
        raise ValueError("write %d letters from A to D, without spaces" % QUESTIONS_PER_LEVEL)
    wrong = [number for number, (record, answer) in enumerate(zip(chosen, answers), 1) if record["answer"] != answer]
    return len(chosen) - len(wrong), wrong


def main(arguments):
    if len(arguments) != 2 or arguments[0] not in LEVELS.values():
        print("usage: python -m scripts.quiz junior|mid|senior ANSWERS", file=sys.stderr)
        return 2
    try:
        right, wrong = grade(*arguments, load()[0])
    except ValueError as error:
        print("error: %s" % error, file=sys.stderr)
        return 2
    print("%d of %d right." % (right, QUESTIONS_PER_LEVEL))
    if wrong:
        print("Review: " + ", ".join(map(str, wrong)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
