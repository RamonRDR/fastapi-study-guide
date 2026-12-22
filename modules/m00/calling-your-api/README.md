# Calling Your API with curl and Python

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Send requests to the local service with curl and urllib and read status, headers and body

## Prerequisites

[Auto-reload, Logs and Debugging](../reload-and-debugging/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A client is any program that sends HTTP requests. In this lesson you use two: curl, for quick checks in the terminal, and urllib, from the Python standard library, for scripts.

Always read three things: the status says what happened, the Content-Type header says how to interpret the body, and the body has the data or the error.

The two clients treat errors differently. For curl, a 404 is a normal answer and the command succeeds. In urllib, a 4xx or 5xx status raises HTTPError, and that object also works as the response, with status, headers and body.

## Examples

Start the current Inventory Service in one terminal:

```bash
python inventory-service/app/main.py --port 8000
```

In a second terminal, send three requests. The option -i shows the status and the headers:

```bash
curl http://127.0.0.1:8000/health
curl -i http://127.0.0.1:8000/products/CBL-001
curl -i http://127.0.0.1:8000/products/ZZZ-999
```

On Windows, write curl.exe, because in some PowerShell versions curl is another command:

```powershell
curl.exe -i http://127.0.0.1:8000/products/CBL-001
```

The Python client is in the file call_service.py of the M00 solution folder. It ignores proxies, because the service is on your own computer:

```python
import json
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8000"
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def show(path):
    try:
        response = opener.open(BASE + path, timeout=10)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        body = json.load(response)
        print(response.status, response.headers["Content-Type"])
        print(body)


show("/products/CBL-001")
show("/products/ZZZ-999")
```

```bash
python inventory-service/steps/m00/solution/call_service.py
```

## Expected results

The three curl bodies are the lines below. The second response has status 200; the third has status 404 and the type application/problem+json:

```text
{"status":"ok","serviceVersion":"0.1.0"}
{"id":1,"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":120}
{"type":"about:blank","title":"Not Found","status":404,"detail":"No product has this SKU."}
```

The Python client prints dictionaries, not JSON text:

```text
200 application/json
{'id': 1, 'sku': 'CBL-001', 'name': 'USB-C cable 1 m', 'category': 'cables', 'priceCents': 1290, 'quantity': 120}
404 application/problem+json
{'type': 'about:blank', 'title': 'Not Found', 'status': 404, 'detail': 'No product has this SKU.'}
```

## Common errors

Connection refused: the service is not running or uses another port. Checking only that there is a body: errors have a body too, so look at the status first. An uncaught HTTPError in Python: handle it as the example does. Assuming that every error looks the same: here the service uses its own format, different from the detail field that you saw in your first application.

## Safety

These requests only read fictional data. When you call a real API, set a timeout, as the example does, and never write tokens or passwords in the code or in the URL.

## Guided activity

Request /products/abc with curl -i and compare the status with that of ZZZ-999. One SKU has a valid format and does not exist; the other is not a SKU at all. Then add the same path to the Python client and run it again.

## Summary

Read the status, then the content type, then the body, and remember that curl shows an HTTP error while urllib raises it.

## Navigation

[Guide](../../../README.md) · [Previous: Auto-reload, Logs and Debugging](../reload-and-debugging/README.md)
