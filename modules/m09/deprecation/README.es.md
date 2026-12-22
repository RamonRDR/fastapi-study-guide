# Deprecación y sunset

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Marcar operaciones como deprecadas y comunicar un plazo de retirada

## Prerrequisitos

[Estrategias de versionado de API](../versioning-strategies/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Deprecated significa: todavía funciona, pero no lo uses en código nuevo. La eliminación viene después, en una fecha anunciada.

Hay señales para personas y para programas. `deprecated=True` marca la operación en el documento, y `/docs` la muestra tachada. El header `Deprecation` da la fecha a partir de la cual está obsoleta, `Sunset` la fecha después de la cual puede dejar de funcionar, y `Link` con `successor-version` la dirección nueva.

Un buen plan tiene pasos: publicar la versión nueva, anunciar las fechas, medir quién usa todavía la antigua, hablar con esos clientes, eliminar. Después de la eliminación, el 410 explica que la dirección existió y ya no está.

## Ejemplos

La versión 1 está obsoleta, la versión 2 es la sucesora y la versión 0 ya se eliminó. Las fechas son ficticias:

El ejemplo es el archivo `inventory-service/steps/m09/examples/deprecation.py`:

```python
from datetime import datetime, timezone
from email.utils import format_datetime

from fastapi import APIRouter, Depends, FastAPI, HTTPException, Response

app = FastAPI(title="Deprecation")
DEPRECATED = datetime(2030, 1, 31, tzinfo=timezone.utc)
SUNSET = datetime(2030, 7, 31, tzinfo=timezone.utc)


def announce(response: Response):
    response.headers["Deprecation"] = f"@{int(DEPRECATED.timestamp())}"
    response.headers["Sunset"] = format_datetime(SUNSET, usegmt=True)
    response.headers["Link"] = '</v2/product>; rel="successor-version"'


v1 = APIRouter(prefix="/v1", deprecated=True, dependencies=[Depends(announce)])


@v1.get("/product")
def old_product():
    return {"sku": "CBL-001", "price": 12.9}


@app.get("/v2/product")
def new_product():
    return {"sku": "CBL-001", "price_cents": 1290}


@app.get("/v0/product", include_in_schema=False)
def removed_product():
    raise HTTPException(410, "Version 0 was removed. Use /v2/product.")


@app.get("/deprecated-operations", include_in_schema=False)
def deprecated_operations():
    return [path for path, methods in app.openapi()["paths"].items() if methods["get"].get("deprecated")]


app.include_router(v1)
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn deprecation:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i http://127.0.0.1:8000/v1/product
curl http://127.0.0.1:8000/v2/product
curl -i http://127.0.0.1:8000/v0/product
curl http://127.0.0.1:8000/deprecated-operations
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
deprecation: @1896048000
sunset: Wed, 31 Jul 2030 00:00:00 GMT
link: </v2/product>; rel="successor-version"
{"sku":"CBL-001","price":12.9}

200 application/json
{"sku":"CBL-001","price_cents":1290}

410 application/json
{"detail":"Version 0 was removed. Use /v2/product."}

200 application/json
["/v1/product"]
```

La versión 1 respondió normalmente y anunció su fin en tres headers. `Deprecation` usa los segundos desde 1970 después de una `@`, y `Sunset` usa el formato de fecha de HTTP. La versión 0 respondió 410, y el documento marca solo la versión 1.

## Errores comunes

Marcar como obsoleta sin ofrecer sustituta: el cliente no tiene adónde ir. Anunciar sin medir: registra el uso por cliente antes de eliminar. `Sunset` antes de `Deprecation`: las fechas deben estar en orden.

## Seguridad

Hasta la eliminación, la versión antigua sigue recibiendo correcciones de seguridad. Apágala unos minutos antes de la fecha final, con aviso: eso encuentra clientes olvidados mientras todavía hay tiempo.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m09/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Marca tu versión 1 con `deprecated=True` en el router y añade los tres headers con una dependencia. Confirma con `curl -i` que la versión 2 no los tiene.

## Resumen

Anuncia con fechas y una sucesora, mide el uso y solo entonces elimina.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Estrategias de versionado de API](../versioning-strategies/README.es.md) · [Siguiente: GraphQL y WebSockets en resumen](../graphql-and-websockets/README.es.md)
