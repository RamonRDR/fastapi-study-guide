# Clases de respuesta y media types

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Devolver JSON, texto plano, archivos y streams con la clase de respuesta correcta

## Prerrequisitos

[Un contrato de error consistente](../error-contract/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

JSON es solo el valor por defecto. Una clase de respuesta define el media type y cómo se envía el contenido: `PlainTextResponse`, `HTMLResponse`, `FileResponse`, `StreamingResponse` y `RedirectResponse`.

Con `response_class` en el decorador, devuelves el contenido y la documentación muestra el tipo correcto. Cuando devuelves el propio objeto de respuesta, FastAPI lo envía tal cual, sin `response_model`.

`FileResponse` envía un archivo por partes, sin cargarlo entero. `StreamingResponse` envía lo que produce un generador, trozo a trozo, lo que va bien para una exportación larga.

## Ejemplos

Un texto, una página, un archivo, un CSV producido línea a línea y una redirección:

El ejemplo es el archivo `inventory-service/steps/m04/examples/response_classes.py`:

```python
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse, PlainTextResponse, RedirectResponse, StreamingResponse

app = FastAPI(title="Response classes")
MANUAL = Path(__file__).parent / "files" / "lamp-manual.txt"


@app.get("/label", response_class=PlainTextResponse)
def read_label():
    return "CBL-001 | USB-C cable 1 m"


@app.get("/panel", response_class=HTMLResponse)
def read_panel():
    return "<h1>Inventory</h1>"


@app.get("/manual")
def download_manual():
    return FileResponse(MANUAL, media_type="text/plain", filename="lamp-manual.txt")


def csv_rows():
    yield "sku,quantity\n"
    for sku, quantity in (("CBL-001", 120), ("LMP-001", 15)):
        yield f"{sku},{quantity}\n"


@app.get("/export")
def export_products():
    return StreamingResponse(csv_rows(), media_type="text/csv")


@app.get("/manuals/lamp")
def old_manual_address():
    return RedirectResponse("/manual", status_code=308)
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn response_classes:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i http://127.0.0.1:8000/label
curl -i http://127.0.0.1:8000/panel
curl -i http://127.0.0.1:8000/manual
curl -i http://127.0.0.1:8000/export
curl -i http://127.0.0.1:8000/manuals/lamp
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 text/plain
CBL-001 | USB-C cable 1 m

200 text/html
<h1>Inventory</h1>

200 text/plain
content-disposition: attachment; filename="lamp-manual.txt"
Desk lamp LMP-001
Use a bulb of up to 10 W.

200 text/csv
sku,quantity
CBL-001,120
LMP-001,15

308
location: /manual
```

Cada respuesta tiene su media type. `content-disposition` pide al navegador que descargue el archivo con ese nombre. El 308 no tiene cuerpo: `location` dice dónde está ahora el recurso.

## Errores comunes

Devolver un diccionario en una ruta con `PlainTextResponse`: el servidor responde 500, porque esperaba texto. Un error en medio de un stream: el estado 200 ya se envió, así que comprueba lo que puedas antes de empezar. Una ruta relativa de archivo: depende de la carpeta desde la que se inició el servidor, así que constrúyela a partir de `__file__`.

## Seguridad

Nunca construyas una ruta de archivo con un valor del cliente; usa un identificador y busca la ruta en una lista tuya. Al poner datos en HTML, escápalos, porque un nombre podría contener un script.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m04/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Añade GET /products/{sku}/label, que responde text/plain con el SKU y el nombre, separados por una barra vertical. Conserva el 404 para productos desconocidos.

## Resumen

Elige la clase según el contenido y recuerda que un objeto de respuesta devuelto sale tal cual.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Un contrato de error consistente](../error-contract/README.es.md) · [Siguiente: Headers de respuesta y Location](../response-headers/README.es.md)
