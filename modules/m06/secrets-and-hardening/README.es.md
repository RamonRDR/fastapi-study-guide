# Secretos, límites de tasa y hardening

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mantener los secretos fuera del código, limitar solicitudes abusivas y revisar un checklist de hardening

## Prerrequisitos

[Configuración de CORS](../cors/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Hardening significa quitar lo que no hace falta y limitar el resto. Los secretos vienen de variables de entorno o de un gestor de secretos, nunca del código ni de Git. `SecretStr` evita una impresión accidental, porque muestra solo asteriscos.

Un límite de tasa frena a quien prueba contraseñas. El ejemplo cuenta solicitudes por cliente en una ventana de 60 segundos y responde 429 con `Retry-After`, que dice cuánto esperar.

Un checklist antes de publicar:

- HTTPS delante de la aplicación, y un usuario sin derechos de administrador ejecutándola.
- Cada ruta con su regla, y pruebas para 401 y 403.
- Secretos fuera del código, con un plan para cambiarlos.
- Límites para intentos de inicio de sesión, tamaño del cuerpo y tamaño de página.
- Errores sin detalles internos, y logs sin contraseñas ni tokens.
- Dependencias con versiones fijas, actualizadas cuando sale una corrección.
- La documentación en `/docs` cerrada cuando la API no es pública.

## Ejemplos

El ejemplo oculta la clave, quita la documentación y limita los intentos:

El ejemplo es el archivo `inventory-service/steps/m06/examples/secrets_and_hardening.py`:

```python
import os
import secrets
import time
from threading import Lock
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request
from pydantic import SecretStr

# None removes /docs, /redoc and /openapi.json.
app = FastAPI(title="Secrets and hardening", openapi_url=None)
SECRET_KEY = SecretStr(os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32))
LIMIT, WINDOW = 3, 60
lock = Lock()
windows: dict[str, tuple[float, int]] = {}


def limit_requests(request: Request):
    client, now = request.client.host, time.monotonic()
    with lock:
        for name in [name for name, (start, _) in windows.items() if now - start >= WINDOW]:
            del windows[name]
        start, count = windows.get(client, (now, 0))
        windows[client] = (start, count + 1)
    if count >= LIMIT:
        raise HTTPException(429, "Too many requests.", headers={"Retry-After": str(WINDOW)})


@app.get("/configuration")
def configuration():
    return {"secretKey": str(SECRET_KEY), "longEnough": len(SECRET_KEY.get_secret_value()) >= 32}


@app.post("/login-attempts", dependencies=[Depends(limit_requests)])
def attempt():
    return {"accepted": True}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn secrets_and_hardening:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/configuration
curl -i http://127.0.0.1:8000/docs
curl -X POST http://127.0.0.1:8000/login-attempts
curl -X POST http://127.0.0.1:8000/login-attempts
curl -X POST http://127.0.0.1:8000/login-attempts
curl -i -X POST http://127.0.0.1:8000/login-attempts
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"secretKey":"**********","longEnough":true}

404 application/json
{"detail":"Not Found"}

200 application/json
{"accepted":true}

200 application/json
{"accepted":true}

200 application/json
{"accepted":true}

429 application/json
retry-after: 60
{"detail":"Too many requests."}
```

La clave existe y no se mostró. `/docs` responde 404. Los tres primeros intentos pasaron y el cuarto recibió 429. Después de 60 segundos la cuenta empieza de nuevo.

## Errores comunes

Borrar un secreto en un nuevo commit: sigue en el historial, así que cambia el secreto. Un límite en memoria con varios workers: cada proceso cuenta solo; usa un almacén compartido, como Redis, o el límite del proxy. Todos los clientes con la misma dirección: detrás de un proxy, configura cuál es de confianza para informar el origen, y nunca confíes en `X-Forwarded-For` de cualquiera.

## Seguridad

Un límite por dirección frena a un atacante, no un ataque distribuido, y puede bloquear a personas que comparten una red. Combínalo con contraseñas largas, monitoreo y un segundo factor. Nunca pruebes límites ni ataques en un sistema que no es tuyo.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m06/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Limita POST /token a 5 intentos por minuto. Después compara tu lista de la primera actividad con las rutas: cada una debe tener su regla.

En los comandos, cambia la palabra TOKEN por el valor de `access_token` del último inicio de sesión.

Para comparar con la referencia, detén tu servidor y ejecuta la solución:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/solution --host 127.0.0.1 --port 8000
```

Envía estas solicitudes:

```bash
curl -i http://127.0.0.1:8000/products
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-bruno.txt"
curl http://127.0.0.1:8000/products -H "Authorization: Bearer TOKEN"
curl -i -X PUT http://127.0.0.1:8000/products/CBL-001/stock -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/stock.json"
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-ana.txt"
curl -X PUT http://127.0.0.1:8000/products/CBL-001/stock -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/stock.json"
curl http://127.0.0.1:8000/labels/LMP-001 -H "@inventory-service/steps/m06/requests/api-key.txt"
curl -i http://127.0.0.1:8000/health -H "Origin: http://127.0.0.1:5500"
```

Las respuestas, en orden:

```text
401 application/json
www-authenticate: Bearer
{"detail":"Not authenticated"}

200 application/json
{"access_token":"TOKEN","token_type":"bearer","scope":"stock:read"}

200 application/json
[{"sku":"CBL-001","name":"USB-C cable 1 m","quantity":120},{"sku":"LMP-001","name":"Desk lamp","quantity":25}]

403 application/json
{"detail":"Not enough permissions."}

200 application/json
{"access_token":"TOKEN","token_type":"bearer","scope":"stock:read stock:write"}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","quantity":80}

200 application/json
{"sku":"LMP-001","name":"Desk lamp","quantity":25}

200 application/json
access-control-allow-origin: http://127.0.0.1:5500
x-content-type-options: nosniff
{"status":"ok"}
```

## Resumen

Secretos fuera del código, límites en cada entrada y un checklist antes de publicar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Configuración de CORS](../cors/README.es.md)
