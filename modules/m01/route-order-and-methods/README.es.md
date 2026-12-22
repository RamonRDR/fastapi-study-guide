# Orden de rutas, conflictos y semántica de los métodos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ordenar rutas para evitar conflictos y mantener la semántica HTTP de cada método

## Prerrequisitos

[Leer headers y cookies](../headers-and-cookies/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

FastAPI prueba las rutas en el orden en que las declaraste, y responde la primera que coincide. Un path como /products/{sku} también coincide con /products/latest, porque latest es un texto válido para `sku`. Por eso, los paths fijos van antes que los variables.

Los métodos también tienen reglas compartidas. GET es seguro: no cambia datos. GET, PUT y DELETE son idempotentes: repetir la misma solicitud deja el servidor en el mismo estado que enviarla una vez. POST no tiene esa garantía.

Esto importa cuando falla la red. Un cliente que no recibió la respuesta puede repetir un PUT sin miedo; repetir un POST puede crear un duplicado o sumar dos veces.

## Ejemplos

El mismo conflicto en el orden incorrecto y en el correcto, más un PUT y un POST para repetir:

El ejemplo es el archivo `inventory-service/steps/m01/examples/route_order_and_methods.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="Route order")
stock = {"CBL-001": 120}


# Wrong order: the first route also matches /drafts/latest.
@app.get("/drafts/{name}")
def read_draft(name: str):
    return {"route": "read_draft", "name": name}


@app.get("/drafts/latest")
def latest_draft():
    return {"route": "latest_draft"}


# Right order: the fixed path comes first.
@app.get("/products/latest")
def latest_product():
    return {"route": "latest_product"}


@app.get("/products/{sku}")
def read_product(sku: str):
    return {"route": "read_product", "sku": sku}


@app.put("/stock/{sku}")
def set_stock(sku: str, quantity: int):
    stock[sku] = quantity
    return {"sku": sku, "quantity": stock[sku]}


@app.post("/stock/{sku}/arrivals")
def add_arrival(sku: str, quantity: int):
    stock[sku] = stock.get(sku, 0) + quantity
    return {"sku": sku, "quantity": stock[sku]}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn route_order_and_methods:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/drafts/latest
curl http://127.0.0.1:8000/products/latest
curl http://127.0.0.1:8000/products/CBL-001
curl -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=50"
curl -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=50"
curl -X POST "http://127.0.0.1:8000/stock/CBL-001/arrivals?quantity=50"
curl -X POST "http://127.0.0.1:8000/stock/CBL-001/arrivals?quantity=50"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"route":"read_draft","name":"latest"}

200 application/json
{"route":"latest_product"}

200 application/json
{"route":"read_product","sku":"CBL-001"}

200 application/json
{"sku":"CBL-001","quantity":50}

200 application/json
{"sku":"CBL-001","quantity":50}

200 application/json
{"sku":"CBL-001","quantity":100}

200 application/json
{"sku":"CBL-001","quantity":150}
```

Para /drafts/latest respondió `read_draft`, con el nombre latest, y la función correcta nunca se ejecutó. Con los productos, cada ruta recibió su solicitud. El PUT repetido terminó en 50 las dos veces, mientras que el POST repetido sumó 50 dos veces.

## Errores comunes

La ruta específica responde 422 o devuelve otro recurso: una ruta variable situada antes se quedó con la solicitud. Creer que idempotente significa el mismo estado HTTP: un DELETE repetido puede responder 404, y los datos siguen igual. Un PUT que suma en lugar de reemplazar: rompe la promesa, así que usa POST.

## Seguridad

Una ruta oculta por otra no genera ningún aviso al iniciar. Cuando una ruta tiene reglas propias, como una comprobación de permisos, pruébala con una solicitud real para asegurarte de que es la que responde.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m01/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Añade GET /products/cheapest, que devuelve el producto de menor precio, en la posición correcta. Después haz que los productos desconocidos respondan 404 y que un SKU repetido en POST /products responda 409, con `raise HTTPException(404, "Product not found.")` y `raise HTTPException(409, "This SKU already exists.")`. El módulo sobre errores explica esta clase en detalle.

Para comparar con la referencia, detén tu servidor y ejecuta la solución:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/solution --host 127.0.0.1 --port 8000
```

Envía estas solicitudes:

```bash
curl "http://127.0.0.1:8000/products?category=cables"
curl http://127.0.0.1:8000/products/cheapest
curl http://127.0.0.1:8000/products/LMP-001 -H "X-Request-ID: abc-123"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/new-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/new-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/bad-sku.json"
curl -i -X DELETE http://127.0.0.1:8000/products/CBL-002
curl -i http://127.0.0.1:8000/products/CBL-002
```

Las respuestas, en orden:

```text
200 application/json
[{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":120}]

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":120}

200 application/json
{"sku":"LMP-001","name":"Desk lamp","category":"lighting","priceCents":8990,"quantity":15,"requestId":"abc-123"}

201 application/json
{"name":"HDMI cable 2 m","category":"cables","priceCents":2490,"quantity":40,"sku":"CBL-002"}

409 application/json
{"detail":"This SKU already exists."}

422 application/json
{"detail":[{"type":"string_pattern_mismatch","loc":["body","sku"],"msg":"String should match pattern '^[A-Z]{3}-[0-9]{3}$'","input":"cbl-2","ctx":{"pattern":"^[A-Z]{3}-[0-9]{3}$"}}]}

204 application/json

404 application/json
{"detail":"Product not found."}
```

## Resumen

Declara los paths fijos antes que los variables, y mantén GET sin efectos secundarios y PUT y DELETE seguros para repetir.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Leer headers y cookies](../headers-and-cookies/README.es.md)
