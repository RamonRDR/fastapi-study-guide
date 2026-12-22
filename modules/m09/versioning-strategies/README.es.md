# Estrategias de versionado de API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar el versionado por path, por header y por media type y elegir uno para el servicio

## Prerrequisitos

[Revisar un cambio de contrato](../contract-review/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una versión nueva solo es necesaria para un cambio incompatible. Los cambios compatibles entran en la versión actual. Cada versión mantenida tiene un costo: pruebas, documentación y correcciones.

En la ruta, `/v2/product` es fácil de ver, de probar y de registrar en el log. En un header, la dirección sigue siendo la misma, pero la versión queda escondida. En el media type, con `Accept`, es el formato de cada respuesta el que tiene versión; es el más preciso y el más difícil de usar.

Para la mayoría de los servicios, usa la ruta, solo con la versión principal. Sea cual sea la elección, mantén una única regla y un único dato, y cambia solo los modelos de entrada y salida.

## Ejemplos

El mismo producto en las tres estrategias:

El ejemplo es el archivo `inventory-service/steps/m09/examples/versioning.py`:

```python
from typing import Annotated, Literal

from fastapi import APIRouter, FastAPI, Header, HTTPException, Response
from pydantic import BaseModel

app = FastAPI(title="Versioning")
MEDIA_TYPES = {"application/vnd.inventory.v1+json": 1, "application/vnd.inventory.v2+json": 2}


class ProductV1(BaseModel):
    sku: str
    price: float


class ProductV2(BaseModel):
    sku: str
    price_cents: int


# One rule and one piece of data; only the format of the answer has versions.
def product(version: int) -> ProductV1 | ProductV2:
    data = {"sku": "CBL-001", "price_cents": 1290}
    return ProductV2(**data) if version == 2 else ProductV1(sku=data["sku"], price=data["price_cents"] / 100)


v1, v2 = APIRouter(prefix="/v1"), APIRouter(prefix="/v2")


@v1.get("/product")
def by_path_v1() -> ProductV1:
    return product(1)


@v2.get("/product")
def by_path_v2() -> ProductV2:
    return product(2)


app.include_router(v1)
app.include_router(v2)


@app.get("/by-header")
def by_header(response: Response, x_api_version: Annotated[Literal["1", "2"], Header()] = "1") -> ProductV1 | ProductV2:
    response.headers["Vary"] = "X-API-Version"
    return product(int(x_api_version))


def quality(accept: str, media_type: str) -> float:
    """Return the q of the most specific range of Accept that includes the media type."""
    found, q = 0, 0.0
    for item in accept.lower().split(","):
        name, *parameters = (part.strip() for part in item.split(";"))
        level = {"*/*": 1, "application/*": 2, media_type: 3}.get(name, 0)
        if level > found:
            weights = [p[2:] for p in parameters if p.startswith("q=")]
            try:
                found, q = level, float(weights[0]) if weights else 1.0
            except ValueError:
                continue  # A range with an invalid weight is ignored.
    return q


@app.get("/by-media-type")
def by_media_type(accept: Annotated[str, Header()] = "*/*"):
    # On a tie, max keeps the first one: version 1, so old clients do not break.
    wanted = max(MEDIA_TYPES, key=lambda media_type: quality(accept, media_type))
    if quality(accept, wanted) <= 0:
        raise HTTPException(406, {"supported": list(MEDIA_TYPES)})
    body = product(MEDIA_TYPES[wanted]).model_dump_json()
    return Response(body, media_type=wanted, headers={"Vary": "Accept"})
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn versioning:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/v1/product
curl http://127.0.0.1:8000/v2/product
curl -i http://127.0.0.1:8000/by-header -H "X-API-Version: 2"
curl http://127.0.0.1:8000/by-header
curl -i http://127.0.0.1:8000/by-media-type -H "Accept: application/vnd.inventory.v2+json"
curl http://127.0.0.1:8000/by-media-type -H "Accept: application/vnd.inventory.v1+json;q=0.5, application/vnd.inventory.v2+json"
curl http://127.0.0.1:8000/by-media-type -H "Accept: application/*"
curl http://127.0.0.1:8000/by-media-type -H "Accept: */*, application/vnd.inventory.v1+json;q=0"
curl -i http://127.0.0.1:8000/by-media-type -H "Accept: application/vnd.inventory.v3+json"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"sku":"CBL-001","price":12.9}

200 application/json
{"sku":"CBL-001","price_cents":1290}

200 application/json
vary: X-API-Version
{"sku":"CBL-001","price_cents":1290}

200 application/json
{"sku":"CBL-001","price":12.9}

200 application/vnd.inventory.v2+json
vary: Accept
{"sku":"CBL-001","price_cents":1290}

200 application/vnd.inventory.v2+json
{"sku":"CBL-001","price_cents":1290}

200 application/vnd.inventory.v1+json
{"sku":"CBL-001","price":12.9}

200 application/vnd.inventory.v2+json
{"sku":"CBL-001","price_cents":1290}

406 application/json
{"detail":{"supported":["application/vnd.inventory.v1+json","application/vnd.inventory.v2+json"]}}
```

La versión 1 da el precio en float y la versión 2, en centavos. En el header, sin un valor, la respuesta fue la versión 1, así que los clientes antiguos no se rompieron. `Vary` dice a las cachés que la respuesta depende de ese header. Con dos media types en `Accept`, decidió el peso `q`; con `application/*`, los dos empataron y respondió la versión 1. Un media type desconocido recibió 406 con la lista de los aceptados.

## Errores comunes

Copiar la aplicación entera para la versión nueva: las correcciones llegan solo a una de las copias. Usar la versión más nueva como predeterminada: un cliente que no elige se rompe el día del cambio. Una versión nueva para cada cambio pequeño: nadie la sigue.

## Seguridad

La versión antigua necesita las mismas protecciones que la nueva. Los atacantes buscan direcciones antiguas con reglas antiguas.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m09/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Deja las direcciones actuales como versión 1 y crea un router con el prefijo `/v2`, cuyo modelo tiene `price_cents`. Los dos deben usar el mismo diccionario de productos.

## Resumen

Crea versión solo para lo que rompe, prefiere la ruta y mantén una regla para todas las versiones.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Revisar un cambio de contrato](../contract-review/README.es.md) · [Siguiente: Deprecación y sunset](../deprecation/README.es.md)
