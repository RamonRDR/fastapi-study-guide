# Path operations síncronas o asíncronas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir entre def y async def y explicar cómo FastAPI ejecuta cada uno

## Prerrequisitos

[Pruebas de contrato y de regresión](../../m07/contract-regression-tests/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

FastAPI atiende muchas solicitudes al mismo tiempo en un proceso. El event loop hace la coordinación: ejecuta un fragmento de código a la vez y pasa a otra solicitud cuando encuentra un `await`.

Una ruta con `def` se ejecuta en un thread pool. Puede esperar con código normal, como SQLAlchemy sin async, porque solo se detiene su hilo. El pool tiene 40 hilos por defecto. Una ruta con `async def` se ejecuta en el event loop, así que todo lo lento dentro de ella necesita `await`.

La regla es corta. Si la biblioteca ofrece `await`, usa `async def`. Si la biblioteca es normal, usa `def`. Si no lo sabes, usa `def`. La misma regla vale para las dependencias, y los dos tipos pueden mezclarse.

## Ejemplos

Cada ruta dice dónde se ejecutó:

El ejemplo es el archivo `inventory-service/steps/m08/examples/sync_or_async.py`:

```python
import asyncio
import time
from typing import Annotated

from fastapi import Depends, FastAPI

app = FastAPI(title="Sync or async")


def where() -> str:
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return "thread pool"
    return "event loop"


def sync_dependency() -> str:
    return where()


@app.get("/sync")
def sync_route():
    time.sleep(0.05)  # Waiting here is fine: only this thread stops.
    return {"route": where()}


@app.get("/async")
async def async_route():
    await asyncio.sleep(0.05)  # "await" lets the loop attend other requests.
    return {"route": where()}


@app.get("/mixed")
async def mixed_route(dependency: Annotated[str, Depends(sync_dependency)]):
    return {"route": where(), "dependency": dependency}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn sync_or_async:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/sync
curl http://127.0.0.1:8000/async
curl http://127.0.0.1:8000/mixed
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"route":"thread pool"}

200 application/json
{"route":"event loop"}

200 application/json
{"route":"event loop","dependency":"thread pool"}
```

La ruta con `def` se ejecutó en un hilo y la de `async def`, en el event loop. En la última, la ruta es async, pero su dependencia con `def` fue al thread pool.

## Errores comunes

Pensar que `async def` es siempre más rápido: ayuda cuando hay espera, no cuando hay cálculo. Llamar a una función con `async def` sin `await`: no se ejecuta, y Python solo da un aviso. Usar `time.sleep` o un driver de base de datos normal dentro de `async def`: todas las solicitudes se detienen.

## Seguridad

Los hilos se ejecutan al mismo tiempo, así que dos solicitudes pueden cambiar la misma variable. Protege los datos compartidos con un lock o déjalos en la base de datos.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m08/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

Lee `main.py` y escribe, para cada ruta, dónde se ejecuta y qué espera. Una ruta usa `async def` con una llamada que no tiene `await`. Encuéntrala: la próxima lección la corrige.

## Resumen

`def` para bibliotecas normales, `async def` solo cuando lo lento tiene `await`.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: El event loop y las llamadas bloqueantes](../event-loop-and-blocking/README.es.md)
