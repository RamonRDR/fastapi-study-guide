# Reading Headers and Cookies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read request headers and cookies with Header and Cookie parameters

## Prerequisites

[Choosing Status Codes](../status-codes/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Headers carry information about the request, such as the preferred language or an identifier for tracing. Cookies are small values that the browser stores and sends back in the Cookie header.

Without a marker, a simple argument is a query parameter. `Header()` and `Cookie()` inside `Annotated` tell FastAPI to look somewhere else.

Header names use hyphens, which Python names cannot have. FastAPI converts the underscore: `x_request_id` reads X-Request-ID. Upper and lower case do not matter in header names.

## Examples

One route reads two headers and a cookie, all with defaults:

The example is the file `inventory-service/steps/m01/examples/headers_and_cookies.py`:

```python
from typing import Annotated

from fastapi import Cookie, FastAPI, Header

app = FastAPI(title="Headers and cookies")


@app.get("/context")
def read_context(
    x_request_id: Annotated[str | None, Header()] = None,
    accept_language: Annotated[str, Header()] = "en",
    theme: Annotated[str, Cookie()] = "light",
):
    return {"requestId": x_request_id, "language": accept_language, "theme": theme}
```

Run the example in one terminal:

```bash
python -m uvicorn headers_and_cookies:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/context -H "X-Request-ID: abc-123" -H "Accept-Language: pt-BR" -b "theme=dark"
curl http://127.0.0.1:8000/context
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"requestId":"abc-123","language":"pt-BR","theme":"dark"}

200 application/json
{"requestId":null,"language":"en","theme":"light"}
```

The first answer shows the values sent. In the second, curl sent none of them, so the defaults appear.

## Common errors

The value is always the default: the marker is missing, or the name in the code does not match the header. Testing cookies in /docs: the browser does not let the page set the Cookie header, so use curl. Making a header required without need: tools that do not send it receive 422.

## Safety

The client controls every header and cookie, so neither proves who they are. Do not decide permissions based on a header such as X-User, and do not write tokens or cookies to logs.

## Guided activity

Work in the file `inventory-service/steps/m01/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Make GET /products/{sku} read the optional header X-Request-ID and return it in the field `requestId`, together with the product. Test with and without the header.

## Summary

Use `Header()` and `Cookie()` in `Annotated`; underscores become hyphens, and the values are data from the client, not proof.

## Navigation

[Guide](../../../README.md) · [Previous: Choosing Status Codes](../status-codes/README.md) · [Next: Route Order, Conflicts and Method Semantics](../route-order-and-methods/README.md)
