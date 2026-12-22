# La dependencia del usuario actual

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Obtener el usuario autenticado mediante una dependencia y proteger rutas con ella

## Prerrequisitos

[Emitir y validar tokens](../tokens/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Las rutas no deberían saber de tokens. Una cadena de dependencias hace el trabajo: `oauth2_scheme` toma el token, `get_current_user` lo valida, carga el usuario y lo entrega a la ruta.

El tipo `CurrentUser` declara dos cosas a la vez: esta ruta exige iniciar sesión, y aquí está el usuario. Cuando la ruta no necesita el usuario, pon la dependencia en el router o en el decorador, con `dependencies=[Depends(get_current_user)]`.

El usuario se carga en cada solicitud. Así, una cuenta desactivada deja de funcionar de inmediato, aunque su token no haya expirado.

## Ejemplos

El módulo `auth.py` concentra el inicio de sesión y la validación, y la aplicación solo declara lo que necesita:

En los comandos, cambia la palabra TOKEN por el valor de `access_token` del último inicio de sesión.

El ejemplo es el archivo `inventory-service/steps/m06/examples/current_user.py`:

```python
from auth import CurrentUser, get_current_user, router
from fastapi import APIRouter, Depends, FastAPI

app = FastAPI(title="Current user")
app.include_router(router)
reports = APIRouter(prefix="/reports", dependencies=[Depends(get_current_user)])


@app.get("/me")
def read_me(user: CurrentUser):
    return {"username": user.username, "role": user.role}


@app.delete("/me", status_code=204)
def disable_me(user: CurrentUser):
    user.disabled = True


@reports.get("/stock")
def stock_report():
    return {"items": 145}


app.include_router(reports)
```

`inventory-service/steps/m06/examples/auth.py`:

```python
import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import APIRouter, Depends, HTTPException, Response
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from users import User, authenticate, users

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
ALGORITHM = "HS256"


def unauthorized(detail: str) -> HTTPException:
    return HTTPException(401, detail, headers={"WWW-Authenticate": "Bearer"})


@router.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], response: Response):
    user = authenticate(form.username, form.password)
    if user is None:
        raise unauthorized("Incorrect username or password.")
    expires = datetime.now(timezone.utc) + timedelta(minutes=15)
    response.headers["Cache-Control"] = "no-store"
    return {"access_token": jwt.encode({"sub": user.username, "exp": expires}, SECRET_KEY, algorithm=ALGORITHM),
            "token_type": "bearer"}


def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    try:
        claims = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM], options={"require": ["sub", "exp"]})
    except jwt.InvalidTokenError:
        raise unauthorized("Invalid or expired token.") from None
    user = users.get(claims["sub"])
    if user is None or user.disabled:
        raise unauthorized("Invalid or expired token.")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn current_user:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i http://127.0.0.1:8000/reports/stock
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-bruno.txt"
curl http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"
curl http://127.0.0.1:8000/reports/stock -H "Authorization: Bearer TOKEN"
curl -i -X DELETE http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"
curl -i http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
401 application/json
{"detail":"Not authenticated"}

200 application/json
{"access_token":"TOKEN","token_type":"bearer"}

200 application/json
{"username":"bruno","role":"viewer"}

200 application/json
{"items":145}

204 application/json

401 application/json
{"detail":"Invalid or expired token."}
```

El informe no tiene parámetro para el usuario, pero el router lo protege. Después de que el usuario desactivó la cuenta, el mismo token, aún dentro de su validez, recibió 401.

Tu token es un texto largo, distinto en cada inicio de sesión; aquí la palabra TOKEN está en su lugar.

## Errores comunes

Leer el token de nuevo en cada ruta: la regla acaba con versiones distintas; usa una dependencia. Proteger ruta por ruta y olvidar la nueva: protege el router. Confiar en un nombre que viene en el cuerpo o en la URL: la identidad viene solo del token.

## Seguridad

El inicio de sesión, el token inválido y la cuenta desactivada dan el mismo tipo de respuesta, 401. Nunca devuelvas el propio objeto `User`, porque lleva el hash; la ruta `/me` elige los campos.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m06/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Escribe `get_current_user` y el tipo `CurrentUser` en `security.py`. Protege GET /products y PUT /products/{sku}/stock, y haz que GET /me devuelva el nombre y el rol. GET /health sigue siendo pública.

## Resumen

Una dependencia convierte el token en usuario, y las rutas solo la declaran.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Emitir y validar tokens](../tokens/README.es.md) · [Siguiente: Scopes y autorización por roles](../scopes-and-roles/README.es.md)
