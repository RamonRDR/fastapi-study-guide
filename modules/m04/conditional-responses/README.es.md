# Respuestas vacías y condicionales

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Devolver respuestas 204 y tratar solicitudes condicionales basadas en ETag con 304

## Prerrequisitos

[Paginación, filtros y ordenación](../pagination/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Algunas respuestas no tienen cuerpo. El 204 dice que funcionó y no hay nada que mostrar. El 304 dice que la copia que el cliente ya tiene sigue siendo válida.

Un ETag es una etiqueta de la versión actual de un recurso. El cliente la guarda y la envía de vuelta en `If-None-Match`; si la etiqueta es la misma, el servidor responde 304 y ahorra la transferencia.

La misma etiqueta protege la escritura. Con `If-Match`, el cliente dice qué versión leyó; si el recurso cambió desde entonces, el servidor responde 412, y nadie sobrescribe el trabajo de otra persona sin darse cuenta.

## Ejemplos

El header con la etiqueta está en un archivo, porque contiene comillas y cada terminal las trata de una forma. Así funciona en todos los sistemas:

El ejemplo es el archivo `inventory-service/steps/m04/examples/conditional_responses.py`:

```python
from threading import Lock
from typing import Annotated

from fastapi import FastAPI, Header, HTTPException, Response, status

app = FastAPI(title="Conditional responses")
product = {"name": "USB-C cable 1 m", "version": 1}
lock = Lock()


def current_etag() -> str:
    return f'"v{product["version"]}"'


@app.get("/product")
def read_product(response: Response, if_none_match: Annotated[str | None, Header()] = None):
    with lock:
        name, etag = product["name"], current_etag()
    if if_none_match == etag:
        return Response(status_code=status.HTTP_304_NOT_MODIFIED, headers={"ETag": etag})
    response.headers["ETag"] = etag
    return {"name": name}


@app.put("/product", status_code=status.HTTP_204_NO_CONTENT)
def rename_product(name: str, if_match: Annotated[str, Header()]):
    # Compare and change in one step: another request must not run between the two.
    with lock:
        if if_match != current_etag():
            raise HTTPException(status.HTTP_412_PRECONDITION_FAILED, "The product changed. Read it again.")
        product.update(name=name, version=product["version"] + 1)
        etag = current_etag()
    return Response(status_code=status.HTTP_204_NO_CONTENT, headers={"ETag": etag})
```

Esta solicitud usa el archivo `inventory-service/steps/m04/requests/if-none-match.txt`:

```text
If-None-Match: "v1"
```

Esta solicitud usa el archivo `inventory-service/steps/m04/requests/if-match.txt`:

```text
If-Match: "v1"
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn conditional_responses:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i http://127.0.0.1:8000/product
curl -i http://127.0.0.1:8000/product -H "@inventory-service/steps/m04/requests/if-none-match.txt"
curl -i -X PUT "http://127.0.0.1:8000/product?name=USB-C%20cable" -H "@inventory-service/steps/m04/requests/if-match.txt"
curl -i -X PUT "http://127.0.0.1:8000/product?name=Old%20cable" -H "@inventory-service/steps/m04/requests/if-match.txt"
curl -i http://127.0.0.1:8000/product -H "@inventory-service/steps/m04/requests/if-none-match.txt"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
etag: "v1"
{"name":"USB-C cable 1 m"}

304
etag: "v1"

204
etag: "v2"

412 application/json
{"detail":"The product changed. Read it again."}

200 application/json
etag: "v2"
{"name":"USB-C cable"}
```

La primera respuesta trajo la etiqueta `"v1"`, y la segunda confirmó la copia con 304. El PUT con v1 funcionó y creó la v2. El segundo PUT todavía usaba v1, así que recibió 412. En la última solicitud la copia antigua ya no valía, y llegó la respuesta completa.

## Errores comunes

Un ETag sin las comillas dobles: forman parte del valor. Enviar cuerpo con 304 o 204: esos estados no lo permiten. Dejar `If-Match` opcional cuando sobrescribir es un riesgo real: los clientes olvidan enviarlo. Comparar y cambiar en pasos separados: dos solicitudes al mismo tiempo podrían pasar, por eso el ejemplo usa un lock. Con una base de datos, un único UPDATE condicional hace ese trabajo.

## Seguridad

La etiqueta no debe revelar datos internos. Basta un hash del contenido público o un número de versión.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m04/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

En GET /products/{sku}, calcula la etiqueta con un hash de `product.model_dump_json()`, envíala en `ETag` y responde 304 cuando `If-None-Match` sea igual. Pruébalo con curl: copia la etiqueta recibida a un archivo de texto, con el mismo formato del ejemplo.

Para comparar con la referencia, detén tu servidor y ejecuta la solución:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/solution --host 127.0.0.1 --port 8000
```

Envía estas solicitudes:

```bash
curl "http://127.0.0.1:8000/products?sort=-quantity&limit=2"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m04/requests/new-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m04/requests/new-product.json"
curl -i http://127.0.0.1:8000/products/ZZZ-999
curl -i http://127.0.0.1:8000/products/LMP-001
curl http://127.0.0.1:8000/products/LMP-001/label
```

Las respuestas, en orden:

```text
200 application/json
{"items":[{"sku":"CBL-001","name":"USB-C cable 1 m","quantity":120},{"sku":"LMP-001","name":"Desk lamp","quantity":15}],"total":3,"limit":2,"offset":0}

201 application/json
location: /products/CBL-002
{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":40}

409 application/problem+json
{"type":"about:blank","title":"Conflict","status":409,"detail":"The SKU CBL-002 already exists."}

404 application/problem+json
{"type":"about:blank","title":"Not Found","status":404,"detail":"No product has the SKU ZZZ-999."}

200 application/json
etag: "8128efdd129f5d2e"
{"sku":"LMP-001","name":"Desk lamp","quantity":15}

200 text/plain
LMP-001 | Desk lamp
```

## Resumen

El ETag identifica la versión: `If-None-Match` ahorra transferencias con 304, e `If-Match` evita actualizaciones perdidas con 412.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Paginación, filtros y ordenación](../pagination/README.es.md)
