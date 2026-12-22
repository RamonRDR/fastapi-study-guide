# What FastAPI Is

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain what FastAPI is, how it builds on Starlette and Pydantic, and where it fits in a Python backend

## Prerequisites

Basic Python (functions, dictionaries and decorators at reading level) and basic HTTP (method, status and JSON body). Nothing to install yet.

## Concepts

FastAPI is a Python framework for building web APIs. You write ordinary functions, add type hints, and FastAPI uses them to read the request, validate the data, build the response and document the API.

It stands on two libraries. Starlette handles the web part: routing, requests, responses and middleware. Pydantic handles the data part: it checks types and converts between JSON and Python objects.

FastAPI is not a server and not a complete backend. An ASGI server such as Uvicorn runs the application. The database, the login and the deployment are your choices; this guide covers the first two and leaves deployment to its own guide.

## Examples

This is a complete application. Read it now; you will run a version of it later in this module.

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}
```

The decorator says which method and path the function answers. The function returns a dictionary, and FastAPI turns it into JSON.

## Expected results

A GET request to /health receives status 200 and the JSON body `{"status":"ok"}`. FastAPI also generates an OpenAPI document and interactive pages from the same code.

## Common errors

Thinking that FastAPI replaces the server: without an ASGI server nothing listens on a port. Expecting type hints to be only comments: in FastAPI they change behavior, because they define validation. Calling the framework fast and stopping there: a slow query stays slow in any framework.

## Safety

This lesson only shows code. In the rest of the module, every example listens on 127.0.0.1, so only your own computer can reach it.

## Guided activity

Make three columns: Starlette, Pydantic and your code. Place each task in one column: match the path /health, reject text where a number is expected, decide that stock cannot be negative.

## Summary

FastAPI connects your typed Python functions to HTTP, using Starlette for the web layer and Pydantic for the data, and an ASGI server runs the result.

## Navigation

[Guide](../../../README.md) · [Next: Python, Virtual Environments and Pinned Dependencies](../python-environment/README.md)
