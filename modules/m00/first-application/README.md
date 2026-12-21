# Your First FastAPI Application

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write and run a minimal application that answers a JSON health check

## Prerequisites

[ASGI and the Uvicorn Server](../asgi-and-uvicorn/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A path operation joins an HTTP method, a path and a Python function. The decorator @app.get registers the function that follows it for GET requests to one path.

When the function returns a dictionary, FastAPI converts it to JSON, sets the content type and answers with status 200. A path that nobody registered receives 404.

A health check is a small route that says the service is running. People and monitoring tools call it before looking at anything else.

## Examples

Start the application from the M00 start folder, which has no routes yet:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/start --host 127.0.0.1 --port 8000
```

In a second terminal, ask for /health and see the 404:

```bash
curl -i http://127.0.0.1:8000/health
```

Stop the server with Ctrl+C. Open main.py in the start folder and complete it so that it looks like this:

```python
from fastapi import FastAPI

app = FastAPI(title="Inventory Service", version="0.0.1")


@app.get("/health")
def health():
    return {"status": "ok"}
```

Start the server again with the same command and repeat the curl command. To compare with the reference, run the solution instead:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/solution --host 127.0.0.1 --port 8000
```

## Expected results

Before the change, the answer is status 404 with the body `{"detail":"Not Found"}`. After it, the response has these lines, next to date and server headers:

```text
HTTP/1.1 200 OK
content-length: 15
content-type: application/json

{"status":"ok"}
```

## Common errors

Still 404 after editing: you did not save the file or did not restart the server. 405 Method Not Allowed: the path exists, but not for the method you sent. An IndentationError or SyntaxError at startup: read the last line of the message, which names the file and line. Forgetting the @ sign: the function exists, but no route is registered.

## Safety

A health check is usually open to anyone who can reach the service. Return only that it works, never passwords, paths or settings.

## Guided activity

In the main.py of the start folder, add a second route, GET /about, that returns the name of the service and your fictional warehouse. Start the server with the start folder command, request it with curl and check the status and the content type.

## Summary

Create the app, register a function with @app.get, return a dictionary, and FastAPI answers with JSON and status 200.

## Navigation

[Guide](../../../README.md) · [Previous: ASGI and the Uvicorn Server](../asgi-and-uvicorn/README.md) · [Next: Interactive Docs: Swagger UI and ReDoc](../interactive-docs/README.md)
