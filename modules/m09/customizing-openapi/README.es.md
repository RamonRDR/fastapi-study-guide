# Personalizar el documento OpenAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Personalizar metadatos, servers y el esquema sin romper la generación

## Prerrequisitos

[Documentar operaciones](../documenting-operations/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

La mayor parte de la personalización se hace en los argumentos de `FastAPI`: `title`, `version`, `summary`, `license_info`, `servers` y `openapi_tags`. `version` es la versión de tu API, no la de FastAPI.

El `operationId` es el nombre que los clientes generados dan a sus funciones. El predeterminado es largo; `generate_unique_id_function` permite uno corto. Cada uno debe ser único, y cambiarlo después rompe a quien generó un cliente.

Para el resto, sustituye `app.openapi` por una función que llama a `get_openapi`, cambia el resultado y lo guarda. Los nombres creados por ti empiezan por `x-`, como exige el estándar.

## Ejemplos

El ejemplo define los datos de la API, un `operationId` corto y una extensión:

El ejemplo es el archivo `inventory-service/steps/m09/examples/customizing.py`:

```python
from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
from fastapi.routing import APIRoute


def operation_id(route: APIRoute) -> str:
    return route.name  # Generated clients use this name for their functions.


app = FastAPI(
    title="Inventory API",
    version="2.1.0",
    summary="Stock of a fictional store.",
    license_info={"name": "MIT", "identifier": "MIT"},
    servers=[{"url": "http://127.0.0.1:8000", "description": "Local practice"}],
    generate_unique_id_function=operation_id,
)


@app.get("/stock")
def read_stock() -> dict[str, int]:
    return {"CBL-001": 120}


def custom_openapi():
    if not app.openapi_schema:
        document = get_openapi(title=app.title, version=app.version, summary=app.summary, routes=app.routes,
                               license_info=app.license_info, servers=app.servers)
        document["info"]["x-audience"] = "internal"
        app.openapi_schema = document
    return app.openapi_schema


app.openapi = custom_openapi
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn customizing:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/openapi.json
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"openapi":"3.1.0","info":{"title":"Inventory API","summary":"Stock of a fictional store.","license":{"name":"MIT","identifier":"MIT"},"version":"2.1.0","x-audience":"internal"},"servers":[{"url":"http://127.0.0.1:8000","description":"Local practice"}],"paths":{"/stock":{"get":{"summary":"Read Stock","operationId":"read_stock","responses":{"200":{"description":"Successful Response","content":{"application/json":{"schema":{"additionalProperties":{"type":"integer"},"type":"object","title":"Response Read Stock"}}}}}}}}}
```

El documento completo es corto porque hay una sola ruta. Mira `read_stock` como `operationId`, la lista `servers` y `x-audience` dentro de `info`.

## Errores comunes

Editar el documento sin partir de `get_openapi`: las rutas nuevas dejan de aparecer. Crearlo en cada solicitud: guárdalo en `app.openapi_schema`. Dos funciones con el mismo nombre en archivos distintos: el `operationId` se repite, y FastAPI da un aviso.

## Seguridad

`servers` es público: no pongas direcciones internas ahí. El botón Try it out envía solicitudes reales al servidor elegido, así que una dirección de producción en la documentación merece atención.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m09/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Añade a `main.py` el summary, los servers y una función que use el nombre de la ruta como `operationId`. Confirma en `/openapi.json` que cada ruta recibió un nombre corto y único.

## Resumen

Usa primero los argumentos, después una función sobre `get_openapi`, y mantén los nombres estables.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Documentar operaciones](../documenting-operations/README.es.md) · [Siguiente: Revisar un cambio de contrato](../contract-review/README.es.md)
