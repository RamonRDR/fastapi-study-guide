# Streaming y respuestas grandes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar resultados grandes por streaming sin cargar todo en memoria

## Prerrequisitos

[Tareas en segundo plano](../background-tasks/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una respuesta normal se construye completa en memoria antes de enviarse. Con una exportación de un millón de filas, pocos clientes bastan para usar toda la memoria. `StreamingResponse` recibe un generador y envía cada parte conforme se produce.

El tamaño no se conoce al inicio, así que no hay `Content-Length`: HTTP/1.1 usa `Transfer-Encoding: chunked`. El cliente empieza a recibir de inmediato.

La fuente de datos también debe venir en partes. Con SQLAlchemy, `yield_per` lee las filas en bloques. Junta varias líneas en cada parte, porque una parte por línea cuesta mucho.

## Ejemplos

El ejemplo exporta un CSV y compara la memoria de las dos formas:

El ejemplo es el archivo `inventory-service/steps/m08/examples/streaming.py`:

```python
import csv
import io
import tracemalloc
from collections.abc import Iterator
from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.responses import StreamingResponse

app = FastAPI(title="Streaming")
Rows = Annotated[int, Query(ge=1, le=1_000_000)]


def movements(rows: int) -> Iterator[dict]:
    """In a real application, a query that reads in blocks."""
    for number in range(1, rows + 1):
        yield {"id": number, "sku": f"CBL-{number % 3 + 1:03}", "change": number % 7 - 3}


def csv_lines(rows: Iterator[dict]) -> Iterator[str]:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, ["id", "sku", "change"])
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
        if buffer.tell() > 16_384:
            yield buffer.getvalue()
            buffer.seek(0)
            buffer.truncate()
    yield buffer.getvalue()


@app.get("/movements.csv")
def export(rows: Rows = 4):
    headers = {"Content-Disposition": 'attachment; filename="movements.csv"'}
    return StreamingResponse(csv_lines(movements(rows)), media_type="text/csv", headers=headers)


def peak_memory(work) -> int:
    tracemalloc.start()
    work()
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return peak


# async, so that no other request uses memory while it measures. Only for this comparison.
@app.get("/memory-comparison")
async def compare():
    complete = peak_memory(lambda: "".join(csv_lines(iter(list(movements(20_000))))))
    streamed = peak_memory(lambda: [None for _ in csv_lines(movements(20_000))])
    return {"rows": 20_000, "streaming_uses_at_least_10_times_less": streamed * 10 < complete}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn streaming:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i http://127.0.0.1:8000/movements.csv
curl http://127.0.0.1:8000/memory-comparison
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 text/csv
transfer-encoding: chunked
content-disposition: attachment; filename="movements.csv"
id,sku,change
1,CBL-002,-2
2,CBL-003,-1
3,CBL-001,0
4,CBL-002,1

200 application/json
{"rows":20000,"streaming_uses_at_least_10_times_less":true}
```

El header `transfer-encoding: chunked` muestra que el tamaño no se conocía. Con 20.000 filas, la versión en partes usó al menos 10 veces menos memoria. La primera línea del CSV contiene los nombres de las columnas.

## Errores comunes

Construir la lista completa y pasarla a `StreamingResponse`: la memoria ya se usó. Cerrar la sesión antes de que termine el generador: ábrela dentro del generador. Cambiar el estado a mitad: ya se envió, así que comprueba todo antes de la primera parte.

## Seguridad

Si ocurre un fallo a mitad, el cliente recibe un archivo incompleto, así que necesita una forma de notarlo, como un conteo de filas. En archivos CSV abiertos en una hoja de cálculo, un texto que empieza por `=` se convierte en fórmula: trata los textos escritos por usuarios.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m08/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

GET /products.csv construye el texto entero. Cámbialo a un generador que abre su propia sesión y usa `StreamingResponse`. Con `curl -i`, confirma el header `transfer-encoding`.

## Resumen

Produce, envía y olvida cada parte, desde la base de datos hasta la red.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tareas en segundo plano](../background-tasks/README.es.md) · [Siguiente: Middleware y tiempo de solicitud](../middleware/README.es.md)
