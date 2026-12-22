# El event loop y las llamadas bloqueantes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Detectar llamadas bloqueantes y moverlas a un pool de hilos

## Prerrequisitos

[Path operations síncronas o asíncronas](../sync-vs-async/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una llamada es bloqueante cuando espera sin devolver el control. En el event loop, eso detiene todo el proceso: ninguna otra solicitud avanza, y ni siquiera `/health` responde.

Hay tres correcciones. Cambiar la ruta a `def`, y FastAPI usa un hilo. Mantener `async def` y pasar la función a `run_in_threadpool`. O usar una biblioteca con `await`.

Los hilos resuelven la espera, no el cálculo pesado, porque Python normalmente ejecuta un cálculo a la vez en cada proceso. Los cálculos largos pertenecen a otro proceso.

## Ejemplos

El ejemplo inicia una pequeña tarea que late cada 10 ms mientras ocurre el trabajo de 300 ms. Si los latidos se detienen, el loop estuvo bloqueado:

El ejemplo es el archivo `inventory-service/steps/m08/examples/blocking.py`:

```python
import asyncio
import time
from contextlib import suppress
from enum import Enum

from fastapi import FastAPI
from fastapi.concurrency import run_in_threadpool

app = FastAPI(title="Blocking calls")


class Mode(str, Enum):
    blocking = "blocking"
    thread_pool = "thread-pool"
    awaited = "awaited"


def old_library_call():
    time.sleep(0.3)  # A driver, a file or an HTTP client without async support.


async def heartbeat(beats: list[float]):
    while True:
        await asyncio.sleep(0.01)
        beats.append(time.perf_counter())


@app.get("/work/{mode}")
async def work(mode: Mode):
    beats: list[float] = []
    heart = asyncio.create_task(heartbeat(beats))
    await asyncio.sleep(0)
    if mode is Mode.blocking:
        old_library_call()
    elif mode is Mode.thread_pool:
        await run_in_threadpool(old_library_call)
    else:
        await asyncio.sleep(0.3)
    count = len(beats)
    heart.cancel()
    with suppress(asyncio.CancelledError):
        await heart
    return {"mode": mode, "loop_attended_others": count > 2}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn blocking:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/work/blocking
curl http://127.0.0.1:8000/work/thread-pool
curl http://127.0.0.1:8000/work/awaited
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"mode":"blocking","loop_attended_others":false}

200 application/json
{"mode":"thread-pool","loop_attended_others":true}

200 application/json
{"mode":"awaited","loop_attended_others":true}
```

Con la llamada directa, el loop no atendió a nadie. Con el thread pool y con `await`, el mismo tiempo de espera dejó el loop libre.

## Errores comunes

Mirar solo el tiempo de la ruta lenta: es igual en los tres casos; quienes sufren son los demás. Bloquear sin darse cuenta: leer un archivo grande, DNS, `requests`, un hash de contraseña. Enviar todo al thread pool: con 40 llamadas lentas, la siguiente espera en la cola.

## Seguridad

Una ruta bloqueada basta para detener el servicio, así que un servicio externo lento necesita un timeout. En desarrollo, `PYTHONASYNCIODEBUG=1` hace que el event loop avise sobre pasos de más de 100 ms.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m08/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

Reinicia el servidor. En una terminal, pide los días de entrega varias veces; en otra, pide el health al mismo tiempo:

```bash
curl http://127.0.0.1:8000/products/CBL-001/delivery-days
curl http://127.0.0.1:8000/health
```

Corrige la ruta cambiándola a `def`. Después prueba la otra solución, con `run_in_threadpool`.

## Resumen

Lo que bloquea no va en el event loop: usa `def`, un hilo o `await`.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Path operations síncronas o asíncronas](../sync-vs-async/README.es.md) · [Siguiente: Tareas en segundo plano](../background-tasks/README.es.md)
