# Leer headers y cookies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer headers y cookies de la solicitud con parámetros Header y Cookie

## Prerrequisitos

[Elegir códigos de estado](../status-codes/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Los headers llevan información sobre la solicitud, como el idioma preferido o un identificador para rastrearla. Las cookies son valores pequeños que el navegador guarda y devuelve en el header Cookie.

Sin un marcador, un argumento simple es un parámetro de query. `Header()` y `Cookie()` dentro de `Annotated` le dicen a FastAPI que busque en otro lugar.

Los nombres de headers usan guiones, que los nombres de Python no pueden tener. FastAPI convierte el guion bajo: `x_request_id` lee X-Request-ID. Las mayúsculas y minúsculas no importan en los nombres de headers.

## Ejemplos

Una ruta lee dos headers y una cookie, todos con valor por defecto:

El ejemplo es el archivo `inventory-service/steps/m01/examples/headers_and_cookies.py`:

```python
from typing import Annotated

from fastapi import Cookie, FastAPI, Header

app = FastAPI(title="Headers and cookies")


@app.get("/context")
def read_context(
    x_request_id: Annotated[str | None, Header()] = None,
    accept_language: Annotated[str, Header()] = "en",
    theme: Annotated[str, Cookie()] = "light",
):
    return {"requestId": x_request_id, "language": accept_language, "theme": theme}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn headers_and_cookies:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/context -H "X-Request-ID: abc-123" -H "Accept-Language: pt-BR" -b "theme=dark"
curl http://127.0.0.1:8000/context
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"requestId":"abc-123","language":"pt-BR","theme":"dark"}

200 application/json
{"requestId":null,"language":"en","theme":"light"}
```

La primera respuesta muestra los valores enviados. En la segunda, curl no envió ninguno, así que aparecen los valores por defecto.

## Errores comunes

El valor es siempre el valor por defecto: falta el marcador, o el nombre en el código no corresponde al header. Probar cookies en /docs: el navegador no deja que la página defina el header Cookie, así que usa curl. Hacer obligatorio un header sin necesidad: las herramientas que no lo envían reciben 422.

## Seguridad

El cliente controla todos los headers y cookies, así que ninguno demuestra quién es. No decidas permisos con un header como X-User y no escribas tokens ni cookies en los logs.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m01/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Haz que GET /products/{sku} lea el header opcional X-Request-ID y lo devuelva en el campo `requestId`, junto con el producto. Prueba con y sin el header.

## Resumen

Usa `Header()` y `Cookie()` en `Annotated`; los guiones bajos se convierten en guiones, y los valores son datos del cliente, no pruebas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Elegir códigos de estado](../status-codes/README.es.md) · [Siguiente: Orden de rutas, conflictos y semántica de los métodos](../route-order-and-methods/README.es.md)
