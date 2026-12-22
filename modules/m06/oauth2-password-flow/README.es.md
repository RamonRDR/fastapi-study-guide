# El flujo OAuth2 password

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Implementar el flujo OAuth2 password con OAuth2PasswordBearer y un endpoint de token

## Prerrequisitos

[Hash de contraseñas](../password-hashing/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

En el flujo password, el cliente envía el nombre y la contraseña una vez, a un endpoint de token, y recibe un access token. Las siguientes solicitudes llevan solo el token, en el header `Authorization: Bearer`.

`OAuth2PasswordRequestForm` lee el inicio de sesión. El estándar exige un formulario, no JSON, con los campos `username` y `password`; el paquete python-multipart lo lee. La respuesta necesita `access_token` y `token_type`.

`OAuth2PasswordBearer` toma el token del header y responde 401 cuando falta. `tokenUrl` solo indica a la documentación dónde iniciar sesión y hace que el botón Authorize aparezca en `/docs`.

## Ejemplos

El token de este ejemplo es un texto aleatorio que el servidor recuerda:

En los comandos, cambia la palabra TOKEN por el valor de `access_token` del último inicio de sesión.

El ejemplo es el archivo `inventory-service/steps/m06/examples/oauth2_password_flow.py`:

```python
import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from users import authenticate

app = FastAPI(title="OAuth2 password flow")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
sessions: dict[str, str] = {}


@app.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], response: Response):
    user = authenticate(form.username, form.password)
    if user is None:
        raise HTTPException(401, "Incorrect username or password.", headers={"WWW-Authenticate": "Bearer"})
    token = secrets.token_urlsafe(32)
    sessions[token] = user.username
    response.headers["Cache-Control"] = "no-store"
    return {"access_token": token, "token_type": "bearer"}


@app.get("/me")
def read_me(token: Annotated[str, Depends(oauth2_scheme)]):
    if token not in sessions:
        raise HTTPException(401, "Invalid token.", headers={"WWW-Authenticate": "Bearer"})
    return {"username": sessions[token]}
```

`inventory-service/steps/m06/examples/users.py`:

```python
from dataclasses import dataclass

from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()
DUMMY_HASH = password_hash.hash("nobody has this password")


@dataclass
class User:
    username: str
    role: str
    hashed_password: str
    disabled: bool = False


# Fictional people. Their passwords are in the requests folder, only for this practice.
users = {
    "ana": User("ana", "manager",
                "$argon2id$v=19$m=65536,t=3,p=4$1gc54yRSmWW6fkQc5cY5IQ$lHrloqu71hODRNMXz3+jK5mHPR8BWjHO8m9H/0U9S3w"),
    "bruno": User("bruno", "viewer",
                  "$argon2id$v=19$m=65536,t=3,p=4$ZgLfyD2z8+Zb8ZxeWEaozg$an4+mZCl8UxU+I0WM8tNY4nCJADIVSkyBwiVvP5h8uo"),
}


def authenticate(username: str, password: str) -> User | None:
    user = users.get(username)
    valid = password_hash.verify(password, user.hashed_password if user else DUMMY_HASH)
    return user if user and valid and not user.disabled else None
```

El archivo de la solicitud es `inventory-service/steps/m06/requests/login-ana.txt`:

```text
grant_type=password&username=ana&password=practice-password-ana&scope=stock:read%20stock:write
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn oauth2_password_flow:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i http://127.0.0.1:8000/me
curl -i -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-wrong.txt"
curl -i -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-ana.txt"
curl http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
401 application/json
www-authenticate: Bearer
{"detail":"Not authenticated"}

401 application/json
www-authenticate: Bearer
{"detail":"Incorrect username or password."}

200 application/json
cache-control: no-store
{"access_token":"TOKEN","token_type":"bearer"}

200 application/json
{"username":"ana"}
```

El token ausente y la contraseña incorrecta recibieron 401 con `WWW-Authenticate: Bearer`. El inicio de sesión devolvió el token y, con él, el servidor supo quién llamaba.

Tu token es un texto largo, distinto en cada inicio de sesión; aquí la palabra TOKEN está en su lugar.

## Errores comunes

Enviar JSON al endpoint de token: la respuesta es 422, porque falta el formulario. Instalar FastAPI sin python-multipart: la aplicación no inicia. Decir qué parte estaba mal, el nombre o la contraseña: eso confirma qué usuarios existen.

## Seguridad

La respuesta del inicio de sesión tiene `Cache-Control: no-store`, para que ninguna caché guarde el token. Este flujo es simple y bueno para aprender, pero la guía de seguridad actual de OAuth, la RFC 9700, dice que no se use, porque el cliente ve la contraseña. En un producto nuevo, prefiere el flujo authorization code con PKCE y un proveedor de identidad.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m06/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Añade POST /token con `OAuth2PasswordRequestForm` y tu función `authenticate`, y GET /me, que devuelve el nombre. Por ahora, guarda los tokens en un diccionario. Prueba el inicio de sesión en `/docs` con el botón Authorize.

## Resumen

La contraseña viaja una vez; después, el token identifica al cliente.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Hash de contraseñas](../password-hashing/README.es.md) · [Siguiente: Emitir y validar tokens](../tokens/README.es.md)
