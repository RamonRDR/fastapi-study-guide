# Scopes y autorización por roles

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Restringir operaciones con scopes de OAuth2 y roles y devolver 403 cuando se deniega el acceso

## Prerrequisitos

[La dependencia del usuario actual](../current-user/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Haber iniciado sesión no basta. Un rol describe a la persona, como viewer o manager. Un scope describe lo que un token puede hacer, como `stock:write`. El cliente pide scopes al iniciar sesión, y el servidor concede solo los que el rol permite.

`Security` funciona como `Depends` y añade los scopes que la ruta exige. `SecurityScopes` los lleva a la dependencia, que compara. FastAPI también muestra los scopes en la documentación.

401 significa que el servidor no sabe quién llama: inicia sesión. 403 significa que lo sabe, y la respuesta es no: un nuevo inicio de sesión no ayuda.

## Ejemplos

Ana es manager y Bruno es viewer. Ambos piden los dos scopes:

En los comandos, cambia la palabra TOKEN por el valor de `access_token` del último inicio de sesión.

El ejemplo es el archivo `inventory-service/steps/m06/examples/scopes_and_roles.py`:

```python
import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, Security
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm, SecurityScopes
from users import User, authenticate, users

app = FastAPI(title="Scopes and roles")
SCOPES = {"stock:read": "Read the stock.", "stock:write": "Change the stock."}
ROLE_SCOPES = {"viewer": {"stock:read"}, "manager": {"stock:read", "stock:write"}}
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token", scopes=SCOPES)
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
stock = {"CBL-001": 120}


@app.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = authenticate(form.username, form.password)
    if user is None:
        raise HTTPException(401, "Incorrect username or password.", headers={"WWW-Authenticate": "Bearer"})
    granted = sorted(set(form.scopes) & ROLE_SCOPES[user.role])
    expires = datetime.now(timezone.utc) + timedelta(minutes=15)
    token = jwt.encode({"sub": user.username, "scope": " ".join(granted), "exp": expires}, SECRET_KEY, algorithm="HS256")
    return {"access_token": token, "token_type": "bearer", "scope": " ".join(granted)}


def get_current_user(required: SecurityScopes, token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    challenge = f'Bearer scope="{required.scope_str}"' if required.scopes else "Bearer"
    try:
        claims = jwt.decode(token, SECRET_KEY, algorithms=["HS256"], options={"require": ["sub", "exp"]})
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": challenge}) from None
    user = users.get(claims["sub"])
    if user is None or user.disabled:
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": challenge})
    # The role is read again, so a change of role works before the token expires.
    allowed = set(claims.get("scope", "").split()) & ROLE_SCOPES[user.role]
    if not set(required.scopes) <= allowed:
        raise HTTPException(403, "Not enough permissions.")
    return user


@app.get("/stock")
def read_stock(user: Annotated[User, Security(get_current_user, scopes=["stock:read"])]):
    return stock


@app.put("/stock/{sku}")
def change_stock(sku: str, quantity: int, user: Annotated[User, Security(get_current_user, scopes=["stock:write"])]):
    if sku not in stock:
        raise HTTPException(404, "Product not found.")
    stock[sku] = quantity
    return {"sku": sku, "quantity": quantity, "changedBy": user.username}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn scopes_and_roles:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-bruno.txt"
curl http://127.0.0.1:8000/stock -H "Authorization: Bearer TOKEN"
curl -i -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=80" -H "Authorization: Bearer TOKEN"
curl -i -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=80"
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-ana.txt"
curl -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=80" -H "Authorization: Bearer TOKEN"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"access_token":"TOKEN","token_type":"bearer","scope":"stock:read"}

200 application/json
{"CBL-001":120}

403 application/json
{"detail":"Not enough permissions."}

401 application/json
www-authenticate: Bearer
{"detail":"Not authenticated"}

200 application/json
{"access_token":"TOKEN","token_type":"bearer","scope":"stock:read stock:write"}

200 application/json
{"sku":"CBL-001","quantity":80,"changedBy":"ana"}
```

Bruno recibió solo `stock:read`. Leyó el stock, y su cambio recibió 403. El mismo cambio sin token recibió 401. Ana recibió los dos scopes y cambió la cantidad.

Tu token es un texto largo, distinto en cada inicio de sesión; aquí la palabra TOKEN está en su lugar.

## Errores comunes

Conceder todo scope que el cliente pide: crúzalo siempre con el rol. Escribir `if user.role == ...` en cada ruta: declara scopes y mantén la regla en un lugar. Scopes separados por comas: el estándar usa espacios.

## Seguridad

Da a cada token solo lo que la tarea necesita. El ejemplo lee el rol de nuevo en cada solicitud, así que quien perdió el rol pierde el permiso antes de que el token expire. Los scopes no sustituyen la comprobación del dueño de cada objeto.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m06/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Añade los scopes `stock:read` y `stock:write` y los roles viewer y manager. GET /products exige lectura, y PUT exige escritura. Crea los tipos `StockReader` y `StockWriter`. Confirma los tres resultados: 200, 403 y 401.

## Resumen

El rol limita lo que puede concederse, el scope limita el token, y la denegación es 403.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: La dependencia del usuario actual](../current-user/README.es.md) · [Siguiente: API keys y headers de seguridad](../api-keys-and-security-headers/README.es.md)
