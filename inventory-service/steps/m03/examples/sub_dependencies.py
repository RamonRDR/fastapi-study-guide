from typing import Annotated

from fastapi import Depends, FastAPI, Header

app = FastAPI(title="Sub-dependencies")
calls = {"language": 0}


def get_language(accept_language: Annotated[str, Header()] = "en") -> str:
    calls["language"] += 1
    return "pt" if accept_language.lower().startswith("pt") else "en"


Language = Annotated[str, Depends(get_language)]


def get_greeting(language: Language) -> str:
    return {"pt": "Olá", "en": "Hello"}[language]


Greeting = Annotated[str, Depends(get_greeting)]


@app.get("/welcome")
def welcome(greeting: Greeting, language: Language):
    return {"greeting": greeting, "language": language, "languageCalls": calls["language"]}
