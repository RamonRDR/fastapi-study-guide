# ASGI and the Uvicorn Server

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Describe the ASGI interface and run an application with uvicorn on 127.0.0.1

## Prerequisites

[Python, Virtual Environments and Pinned Dependencies](../python-environment/README.md), with the environment active and the terminal in the repository folder.

## Concepts

ASGI is the agreement between a Python web server and a Python web application. The server speaks HTTP on the network; the application is something the server can call with three arguments: scope, receive and send.

The scope describes the request, such as its type, method and path. The application awaits receive to get the request body and awaits send to deliver the response in parts: first the status and headers, then the body.

Uvicorn is an ASGI server. You tell it where the application is with module:variable, so main:app means the variable app in the file main.py. A FastAPI object is also an ASGI application, which is why Uvicorn can run it.

## Examples

You will rarely write ASGI by hand, but a tiny application shows the agreement. It is in the file asgi_hello.py of the M00 solution folder:

```python
async def app(scope, receive, send):
    if scope["type"] != "http":
        return
    await send({
        "type": "http.response.start",
        "status": 200,
        "headers": [(b"content-type", b"text/plain")],
    })
    await send({"type": "http.response.body", "body": b"Hello from ASGI"})
```

Run it in one terminal:

```bash
python -m uvicorn asgi_hello:app --app-dir inventory-service/steps/m00/solution --host 127.0.0.1 --port 8000
```

Send a request from a second terminal (curl.exe on Windows):

```bash
curl -i http://127.0.0.1:8000/
```

## Expected results

Uvicorn prints lines like these, with another process number, and keeps running:

```text
INFO:     Started server process [4242]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

The curl command prints the status line HTTP/1.1 200 OK, a few headers and the text Hello from ASGI. Press Ctrl+C in the first terminal to stop the server.

## Common errors

Error loading ASGI app: the module or variable name is wrong, or --app-dir points to another folder. Address already in use: another program has port 8000, so stop it or use another port in the command and in the URL. Running main.py with plain python and seeing nothing: the file only defines the application, and a server has to run it.

## Safety

Keep --host 127.0.0.1. The address 0.0.0.0 makes the server accept connections from other machines on your network, and these examples have no protection for that.

## Guided activity

Change the body in asgi_hello.py to your own text, restart the server and request it again. Then change the status to 404 and observe that the text still arrives. Undo your changes at the end.

## Summary

ASGI defines how a server calls an application; Uvicorn is the server, and module:variable tells it which application to run.

## Navigation

[Guide](../../../README.md) · [Previous: Python, Virtual Environments and Pinned Dependencies](../python-environment/README.md) · [Next: Your First FastAPI Application](../first-application/README.md)
