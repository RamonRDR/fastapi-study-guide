# Sub-dependencies, Caching and Annotated Aliases

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Chain sub-dependencies and reuse them through Annotated aliases

## Prerequisites

[Class Dependencies and Dependencies with yield](../class-and-yield-dependencies/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A dependency can declare its own dependencies. FastAPI builds the chain and resolves it from the inside out.

Within one request, each dependency runs only once, even if several others ask for it; the result is reused. On the next request it runs again. If you need a new call each time, there is `Depends(..., use_cache=False)`.

`Annotated` lets you give the whole declaration a name, such as `Language`. The routes become short, and a change in the dependency happens in one place.

## Examples

The route needs the greeting and the language, and the greeting also needs the language:

The example is the file `inventory-service/steps/m03/examples/sub_dependencies.py`:

```python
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
```

Run the example in one terminal:

```bash
python -m uvicorn sub_dependencies:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/welcome -H "Accept-Language: pt-BR"
curl http://127.0.0.1:8000/welcome
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"greeting":"Olá","language":"pt","languageCalls":1}

200 application/json
{"greeting":"Hello","language":"en","languageCalls":2}
```

The counter went up by one in each request, not by two, although two places asked for the language.

## Common errors

Thinking that the cache lasts between requests: it is only for the current one; to keep something longer, use the lifespan, later in this module. A chain with many levels: it is hard to know where a value comes from. Two dependencies that depend on each other: the code does not even load.

## Safety

Order the chain so that the check comes before the work: a dependency that reads private data should depend on the one that identifies the user.

## Guided activity

Work in the file `inventory-service/steps/m03/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Create the alias `PageOptions = Annotated[Page, Depends()]` and use it in the route. Then create a dependency `get_product(sku: Sku)`, which finds the product or answers 404, and use it in GET /products/{sku}.

## Summary

Dependencies form a chain, each one runs once per request, and `Annotated` gives them short names.

## Navigation

[Guide](../../../README.md) · [Previous: Class Dependencies and Dependencies with yield](../class-and-yield-dependencies/README.md) · [Next: Organizing with APIRouter](../routers/README.md)
