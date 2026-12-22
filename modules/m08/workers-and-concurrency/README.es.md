# Workers, concurrencia y límites

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar los workers de uvicorn, los límites de concurrencia y cuándo hace falta una cola de tareas

## Prerrequisitos

[Medir el rendimiento](../measuring-performance/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Un proceso de uvicorn usa alrededor de un núcleo de CPU para Python. Con `--workers 4`, uvicorn inicia cuatro procesos que comparten el mismo puerto. Cada uno tiene su propia memoria, su propio event loop y sus propias conexiones con la base de datos.

Así que nada importante puede vivir en una variable global: un contador, una sesión o una caché tendría un valor distinto en cada proceso. Usa la base de datos o un servicio como Redis.

Todo recurso tiene un límite. Cuando está lleno, rechazar rápido con 503 es mejor que dejar a todos esperando. `--limit-concurrency` hace esto para todo el proceso, y un semáforo lo hace para una ruta costosa.

Una cola de tareas, como Celery, Dramatiq o RQ, es necesaria cuando el trabajo es largo, necesita nuevos intentos, debe sobrevivir a un reinicio o usa mucha CPU. La ruta guarda el trabajo y responde 202, y otros procesos lo hacen.

## Ejemplos

El ejemplo tiene un contador en memoria y un informe que acepta dos a la vez. La simulación pide cinco informes juntos:

El ejemplo es el archivo `inventory-service/steps/m08/examples/workers.py`:

```python
import asyncio
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query

app = FastAPI(title="Workers and concurrency")
visits = 0
report_slots = asyncio.Semaphore(2)


@app.get("/visits")
async def count_visit():
    global visits
    visits += 1  # Each worker process has its own number.
    return {"visits_in_this_process": visits}


@app.get("/report")
async def report():
    if report_slots.locked():
        raise HTTPException(503, "Too many reports now.", headers={"Retry-After": "5"})
    async with report_slots:
        await asyncio.sleep(0.05)
        return {"report": "ready"}


@app.get("/simulation")
async def simulate(jobs: Annotated[int, Query(ge=1, le=20)] = 5):
    async def one():
        try:
            return (await report())["report"]
        except HTTPException as error:
            return str(error.status_code)

    results = await asyncio.gather(*(one() for _ in range(jobs)))
    return {"ready": results.count("ready"), "refused": results.count("503")}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn workers:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/visits
curl http://127.0.0.1:8000/visits
curl http://127.0.0.1:8000/report
curl http://127.0.0.1:8000/simulation?jobs=5
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"visits_in_this_process":1}

200 application/json
{"visits_in_this_process":2}

200 application/json
{"report":"ready"}

200 application/json
{"ready":2,"refused":3}
```

Con un proceso, el contador va de 1 a 2. En la simulación, dos informes quedaron listos y tres se rechazaron de inmediato. Si añades `--workers 2` al comando y repites `/visits`, los números se mezclan, porque hay dos contadores.

## Errores comunes

Usar `--workers` con `--reload`: no funcionan juntos. Más workers de los que soporta la máquina: la memoria se acaba y la CPU cambia de uno a otro todo el tiempo; empieza con el número de núcleos y mide. 4 workers con 15 conexiones cada uno: la base de datos recibe hasta 60.

## Seguridad

Los límites en memoria del módulo M06 también cuentan por proceso. Con 4 workers, un límite de 5 intentos puede permitir 20.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m08/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

Busca variables globales en `main.py` y decide cuáles fallarían con dos workers. Después añade `--workers 2` a tu comando, crea una alerta y léela varias veces: a veces no se encuentra. Escribe dónde debería vivir ese dato.

Para comparar con la referencia, detén tu servidor y ejecuta la solución:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/solution --host 127.0.0.1 --port 8000
```

Envía estas solicitudes:

```bash
curl -i http://127.0.0.1:8000/products -H "X-Request-ID: practice-0001"
curl -i http://127.0.0.1:8000/products.csv
curl http://127.0.0.1:8000/products/CBL-001/delivery-days
curl -i -X POST http://127.0.0.1:8000/products/LMP-001/alerts
curl http://127.0.0.1:8000/products/LMP-001/alerts
curl -i -X POST http://127.0.0.1:8000/products/XXX-999/alerts
```

Las respuestas, en orden:

```text
200 application/json
x-request-id: practice-0001
x-query-count: 1
[{"sku":"CBL-001","name":"USB-C cable 1 m","supplier":"Fictional Cables"},{"sku":"LMP-001","name":"Desk lamp","supplier":"Fictional Lights"},{"sku":"MSE-001","name":"Wireless mouse","supplier":"Fictional Devices"}]

200 text/csv
transfer-encoding: chunked
sku,quantity
CBL-001,120
LMP-001,25
MSE-001,60

200 application/json
{"sku":"CBL-001","days":7}

202 application/json
{"sku":"LMP-001","alert":"pending"}

200 application/json
{"sku":"LMP-001","alert":"sent"}

404 application/json
{"detail":"Product not found."}
```

## Resumen

Los procesos no comparten memoria; limita lo costoso y envía el trabajo largo a una cola.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Medir el rendimiento](../measuring-performance/README.es.md)
