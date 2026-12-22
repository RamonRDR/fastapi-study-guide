# CORS Configuration

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Configure CORSMiddleware with explicit origins, methods and headers

## Prerequisites

[API Keys and Security Headers](../api-keys-and-security-headers/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A browser does not let the page of one origin read the answers of another. An origin is the scheme, the host and the port together. CORS is how the server says which other origins may read.

Before a request that is not simple, such as a PUT or one with `Authorization`, the browser sends a preflight: an OPTIONS that asks whether the origin, the method and the headers are accepted. `CORSMiddleware` answers it.

List exactly the origins, methods and headers that your page uses. `max_age` says for how many seconds the browser may remember the preflight.

## Examples

The page of this example would live at `http://127.0.0.1:5500`. The commands imitate what the browser sends:

The example is the file `inventory-service/steps/m06/examples/cors.py`:

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="CORS")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_methods=["GET", "PUT"],
    allow_headers=["Authorization", "Content-Type"],
    max_age=600,
)


@app.get("/stock")
def read_stock():
    return {"CBL-001": 120}
```

Run the example in one terminal:

```bash
python -m uvicorn cors:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:5500"
curl -i http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:9999"
curl -i -X OPTIONS http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:5500" -H "Access-Control-Request-Method: PUT"
curl -i -X OPTIONS http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:9999" -H "Access-Control-Request-Method: PUT"
curl -i -X OPTIONS http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:5500" -H "Access-Control-Request-Method: DELETE"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
access-control-allow-origin: http://127.0.0.1:5500
vary: Origin
{"CBL-001":120}

200 application/json
{"CBL-001":120}

200 text/plain
access-control-allow-origin: http://127.0.0.1:5500
access-control-allow-methods: GET, PUT
access-control-max-age: 600
OK

400 text/plain
Disallowed CORS origin

400 text/plain
Disallowed CORS method
```

The known origin received `access-control-allow-origin`. The other one also received the data, but without that header, and a browser would not deliver it to the page. The three preflights show an accepted request, an unknown origin and a method that is not on the list.

## Common errors

Using `*` to finish quickly: it opens the reading to any page. Together with `allow_credentials=True` it is dangerous: the middleware accepts the origin of whoever asks, so any page can read private answers with the cookies of the person. Writing the origin with a slash at the end or without the port: it does not match. An error 500 that appears as a CORS error: look at the server log first.

## Safety

CORS protects the user of a browser and does not protect the API: curl and other programs ignore it. The authentication remains necessary in every route.

## Guided activity

Work in the file `inventory-service/steps/m06/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Add `CORSMiddleware` with the origin `http://127.0.0.1:5500`, the methods GET and PUT, and the headers `Authorization` and `Content-Type`. Add it last, so that it is the outermost layer. Test a preflight for PUT with your own command.

## Summary

CORS lists who may read in the browser; it is not access control.

## Navigation

[Guide](../../../README.md) · [Previous: API Keys and Security Headers](../api-keys-and-security-headers/README.md) · [Next: Secrets, Rate Limits and Hardening](../secrets-and-hardening/README.md)
