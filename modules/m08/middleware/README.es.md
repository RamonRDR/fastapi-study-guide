# Middleware y tiempo de solicitud

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir un middleware que mide el tiempo de la solicitud y añade un ID de solicitud

## Prerrequisitos

[Streaming y respuestas grandes](../streaming-responses/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Un middleware es código alrededor de cada solicitud. Se ejecuta antes de la ruta, llama a `call_next` y recibe la respuesta. Es el lugar de lo que todas las rutas necesitan: un identificador, el tiempo, headers.

El request ID conecta todo lo que ocurrió con una solicitud. Cuando un usuario informa de un error, ese número encuentra las líneas del log. Acepta el ID que viene de otro servicio, para que el mismo número siga la solicitud en todos, pero solo después de validarlo.

`time.perf_counter` mide duraciones. El header `Server-Timing` muestra el tiempo en las herramientas del navegador. El último middleware añadido es el más externo.

## Ejemplos

Este middleware identifica, mide y registra cada solicitud:

El ejemplo es el archivo `inventory-service/steps/m08/examples/request_id.py`:

```python
import logging
import re
import time
from uuid import uuid4

from fastapi import FastAPI, Request

app = FastAPI(title="Request ID")
logger = logging.getLogger("uvicorn.error")
VALID_ID = re.compile(r"[A-Za-z0-9-]{8,64}")


@app.middleware("http")
async def identify_and_measure(request: Request, call_next):
    received = request.headers.get("X-Request-ID", "")
    request.state.request_id = received if VALID_ID.fullmatch(received) else uuid4().hex
    start = time.perf_counter()
    response = await call_next(request)
    milliseconds = (time.perf_counter() - start) * 1000
    response.headers["X-Request-ID"] = request.state.request_id
    response.headers["Server-Timing"] = f"app;dur={milliseconds:.1f}"
    logger.info("%s %s %s %d %.1f ms", request.state.request_id, request.method, request.url.path,
                response.status_code, milliseconds)
    return response


@app.get("/stock")
def read_stock(request: Request):
    return {"CBL-001": 120, "used_the_received_id": request.state.request_id == request.headers.get("X-Request-ID")}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn request_id:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i http://127.0.0.1:8000/stock -H "X-Request-ID: practice-0001"
curl -i http://127.0.0.1:8000/stock -H "X-Request-ID: bad id!"
curl -i http://127.0.0.1:8000/stock
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
x-request-id: practice-0001
{"CBL-001":120,"used_the_received_id":true}

200 application/json
{"CBL-001":120,"used_the_received_id":false}

200 application/json
{"CBL-001":120,"used_the_received_id":false}
```

El primer ID era válido y volvió igual. El segundo tiene un espacio y un `!`, así que el servidor creó otro. Sin el header, también creó uno. Tus respuestas tienen además `server-timing`, y el log del servidor tiene una línea por solicitud.

## Errores comunes

Medir con `time.time()`: el reloj puede corregirse a mitad; usa `perf_counter`. Poner en el middleware una regla de solo algunas rutas: usa una dependencia. Leer el cuerpo ahí: las cargas grandes van a la memoria. El tiempo incluye la ruta, no el envío de una respuesta larga en partes.

## Seguridad

Un header del cliente no es de confianza: sin validación, un salto de línea o un texto muy largo falsificaría el log. No registres tokens, contraseñas, cuerpos ni queries completas.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m08/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

Escribe el middleware en `main.py`: valida el ID con la misma regla, crea uno con `uuid4` cuando haga falta, devuélvelo en la respuesta y registra método, ruta, estado y tiempo. Compara los tiempos de las rutas en el log: ¿cuál es la más lenta?

## Resumen

Un middleware da a cada solicitud una identidad y un tiempo medido.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Streaming y respuestas grandes](../streaming-responses/README.es.md) · [Siguiente: Medir el rendimiento](../measuring-performance/README.es.md)
