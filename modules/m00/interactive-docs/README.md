# Interactive Docs: Swagger UI and ReDoc

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explore the generated /docs and /redoc pages and send a request from them

## Prerequisites

[Your First FastAPI Application](../first-application/README.md), a web browser, and an internet connection for the two documentation pages.

## Concepts

FastAPI reads your routes and types and produces an OpenAPI document, a JSON description of the API, at /openapi.json. You do not write it by hand.

Two pages use that document. Swagger UI, at /docs, lists the operations and can send real requests. ReDoc, at /redoc, is a page for reading.

The pages themselves come from your server, but by default the browser loads their scripts and styles from public content networks. Without internet they stay blank, while /openapi.json still works.

## Examples

Run the M00 solution:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/solution --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/docs in the browser. Expand GET /health, choose Try it out and then Execute. Next, open http://127.0.0.1:8000/redoc and find the same operation.

You can also check the three addresses from a second terminal (curl.exe on Windows):

```bash
curl -I http://127.0.0.1:8000/docs
curl -I http://127.0.0.1:8000/redoc
curl http://127.0.0.1:8000/openapi.json
```

## Expected results

Swagger UI shows the title Inventory Service, version 0.0.1, and after Execute it shows code 200 and the health body. In the terminal, /docs and /redoc answer 200 with text/html, and the OpenAPI document starts like this, shortened here:

```text
{"openapi":"3.1.0","info":{"title":"Inventory Service","version":"0.0.1"},"paths":{"/health":{"get":{...}}}}
```

## Common errors

A blank /docs page: the browser could not load the external files, so check the connection or a blocker. A route is missing from the page: the server is running older code, so restart it and reload the page. Treating Try it out as a simulation: it sends a real request to your server.

## Safety

Execute really runs the operation, so later, with writes, it will change data. The pages also describe your API to anyone who can open them; here only your computer can.

## Guided activity

Stop the solution with Ctrl+C and run your own application from the start folder, with the health route from the previous lesson:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/start --host 127.0.0.1 --port 8000
```

Add a docstring to the health function in the main.py of the start folder, restart this server and reload /docs. Where does the text appear? Then find it in /openapi.json.

## Summary

FastAPI generates OpenAPI from your code; /docs lets you try the API, /redoc lets you read it, and both depend on /openapi.json.

## Navigation

[Guide](../../../README.md) · [Previous: Your First FastAPI Application](../first-application/README.md) · [Next: Project Layout and the Inventory Service](../project-layout/README.md)
