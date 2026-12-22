# API keys y headers de seguridad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aceptar API keys de forma segura y añadir headers de seguridad a las respuestas

## Prerrequisitos

[Scopes y autorización por roles](../scopes-and-roles/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una máquina, como una impresora de etiquetas, no tiene contraseña que escribir. Usa una API key: un texto largo y aleatorio, enviado en un header. La clave identifica un programa, no una persona, y cada cliente tiene la suya.

El servidor guarda solo el hash de la clave. Aquí SHA-256 basta, porque una clave aleatoria de 32 bytes no puede adivinarse, a diferencia de una contraseña. `compare_digest` compara en tiempo constante.

Los headers de seguridad orientan al cliente. `X-Content-Type-Options: nosniff` impide que el navegador adivine otro tipo, y `Cache-Control: no-store` impide copias de respuestas privadas. Un middleware los añade a toda respuesta.

## Ejemplos

Una ruta exige la clave, y todas reciben los headers:

El ejemplo es el archivo `inventory-service/steps/m06/examples/api_keys_and_security_headers.py`:

```python
import hashlib
import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.security import APIKeyHeader

app = FastAPI(title="API keys and security headers")
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)
# Only the hash of each key is stored. The fictional key itself is in the requests folder.
KEY_HASHES = {"label-printer": "0487a1aebeb3cbf2b172da68e7af134d131f98cabafca2ec3d820cd246970a67"}


@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Cache-Control"] = "no-store"
    return response


def get_client(key: Annotated[str | None, Depends(api_key_header)]) -> str:
    received = hashlib.sha256((key or "").encode()).hexdigest()
    for name, stored in KEY_HASHES.items():
        if secrets.compare_digest(received, stored):
            return name
    raise HTTPException(401, "Missing or invalid API key.", headers={"WWW-Authenticate": "APIKey"})


@app.get("/labels/{sku}")
def read_label(sku: str, client: Annotated[str, Depends(get_client)]):
    return {"sku": sku, "client": client}


@app.get("/health")
def health():
    return {"status": "ok"}
```

El archivo de la solicitud es `inventory-service/steps/m06/requests/api-key.txt`:

```text
X-API-Key: practice-key-label-printer
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn api_keys_and_security_headers:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i http://127.0.0.1:8000/labels/CBL-001
curl -i http://127.0.0.1:8000/labels/CBL-001 -H "@inventory-service/steps/m06/requests/api-key.txt"
curl -i http://127.0.0.1:8000/health
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
401 application/json
www-authenticate: APIKey
x-content-type-options: nosniff
cache-control: no-store
{"detail":"Missing or invalid API key."}

200 application/json
x-content-type-options: nosniff
cache-control: no-store
{"sku":"CBL-001","client":"label-printer"}

200 application/json
x-content-type-options: nosniff
cache-control: no-store
{"status":"ok"}
```

Sin la clave, 401. Con ella, el servidor reconoció al cliente por su nombre. Las tres respuestas tienen los headers, incluido el error.

## Errores comunes

Aceptar la clave en la URL: queda en logs y en el historial. Una clave para todos los clientes: no es posible revocar solo una. Una clave sin contenido aleatorio, como un nombre con un año: puede adivinarse, y el hash rápido deja de protegerla.

## Seguridad

La clave de la carpeta requests es ficticia y solo para esta práctica; por eso es un texto legible y está en el repositorio. Crea una real con `secrets.token_urlsafe(32)`, muéstrala una vez y guárdala fuera del código. Con HTTPS, envía también `Strict-Transport-Security`, normalmente en el proxy.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m06/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Protege GET /labels/{sku} con una API key para la impresora de etiquetas. Guarda solo el hash. Añade un middleware con los dos headers y confirma con `curl -i` que un 404 también los tiene.

## Resumen

Una clave aleatoria por cliente, guardada como hash, y headers de seguridad en toda respuesta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Scopes y autorización por roles](../scopes-and-roles/README.es.md) · [Siguiente: Configuración de CORS](../cors/README.es.md)
