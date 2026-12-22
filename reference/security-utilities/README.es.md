# Utilidades de seguridad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Utilidades de seguridad por finalidad, firma, ejemplo y la lección que enseña el tema

## Cómo usar esta página

Cada entrada tiene la finalidad, una firma con las opciones más útiles, un ejemplo y la lección que enseña el tema. Los ejemplos son completos: copia uno a un archivo y ejecútalo. Cuando no se imprime nada, todo `assert` es verdadero. Una función cuyo nombre empieza con `test_` se ejecuta con `python -m pytest`.

## OAuth2PasswordBearer

Lee el token del header `Authorization: Bearer`. Solo extrae el texto: todavía tienes que verificar el token.

Firma:

```text
OAuth2PasswordBearer(tokenUrl, scopes=..., auto_error=...)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer
from fastapi.testclient import TestClient

app = FastAPI()
bearer = OAuth2PasswordBearer(tokenUrl="token")


@app.get("/token-text")
def token_text(token: Annotated[str, Depends(bearer)]):
    return token


client = TestClient(app)
assert client.get("/token-text", headers={"Authorization": "Bearer abc"}).json() == "abc"
assert client.get("/token-text").status_code == 401
```

Lección: [El flujo OAuth2 password](../../modules/m06/oauth2-password-flow/README.es.md)

## OAuth2PasswordRequestForm

Lee el formulario de login: `username`, `password` y la lista `scopes`. No comprueba la contraseña.

Firma:

```text
OAuth2PasswordRequestForm
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.testclient import TestClient

app = FastAPI()


@app.post("/form")
def read_form(form: Annotated[OAuth2PasswordRequestForm, Depends()]):
    return [form.username, form.scopes]


data = {"username": "ana", "password": "practice-only", "scope": "stock:read stock:write"}
assert TestClient(app).post("/form", data=data).json() == ["ana", ["stock:read", "stock:write"]]
```

Lección: [El flujo OAuth2 password](../../modules/m06/oauth2-password-flow/README.es.md)

## Security and SecurityScopes

Como Depends, pero con los scopes que exige la ruta. La dependencia los recibe en `SecurityScopes`.

Firma:

```text
Security(dependency, scopes=...)
```

```python
from typing import Annotated

from fastapi import FastAPI, Security
from fastapi.security import SecurityScopes
from fastapi.testclient import TestClient

app = FastAPI()


def required(scopes: SecurityScopes):
    return scopes.scopes


@app.get("/stock")
def read_stock(scopes: Annotated[list, Security(required, scopes=["stock:read"])]):
    return scopes


assert TestClient(app).get("/stock").json() == ["stock:read"]
```

Lección: [Scopes y autorización por roles](../../modules/m06/scopes-and-roles/README.es.md)

## APIKeyHeader

Lee una clave de un header y la documenta. Compara la clave con `secrets.compare_digest`.

Firma:

```text
APIKeyHeader(name=..., auto_error=...)
```

```python
import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import APIKeyHeader
from fastapi.testclient import TestClient

app = FastAPI()
KEY = secrets.token_urlsafe(32)


@app.get("/report")
def read_report(key: Annotated[str, Depends(APIKeyHeader(name="X-API-Key"))]):
    if not secrets.compare_digest(key.encode(), KEY.encode()):
        raise HTTPException(401, "Invalid key.")
    return "ok"


client = TestClient(app)
assert client.get("/report", headers={"X-API-Key": KEY}).json() == "ok"
assert client.get("/report", headers={"X-API-Key": "other"}).status_code == 401
```

Lección: [API keys y headers de seguridad](../../modules/m06/api-keys-and-security-headers/README.es.md)

## HTTPBearer

Lee un bearer token que viene de otro sistema, cuando tu API no tiene ruta de login.

Firma:

```text
HTTPBearer(auto_error=...)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/scheme")
def scheme(value: Annotated[HTTPAuthorizationCredentials, Depends(HTTPBearer())]):
    return [value.scheme, value.credentials]


assert TestClient(app).get("/scheme", headers={"Authorization": "Bearer abc"}).json() == ["Bearer", "abc"]
```

Solo en esta referencia. Lección relacionada: [La dependencia del usuario actual](../../modules/m06/current-user/README.es.md)

## HTTPBasic

Lee usuario y contraseña enviados en cada solicitud. Solo están codificados, no cifrados, así que HTTPS es obligatorio.

Firma:

```text
HTTPBasic(realm=...)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/who")
def who(user: Annotated[HTTPBasicCredentials, Depends(HTTPBasic())]):
    return user.username


client = TestClient(app)
assert client.get("/who", auth=("ana", "practice-only")).json() == "ana"
assert client.get("/who").headers["www-authenticate"] == "Basic"
```

Solo en esta referencia. Lección relacionada: [Fundamentos de seguridad para APIs](../../modules/m06/security-fundamentals/README.es.md)

## PasswordHash

Crea y verifica hashes Argon2 con la biblioteca pwdlib. La misma contraseña da un hash diferente cada vez.

Firma:

```text
PasswordHash.recommended()
```

```python
from pwdlib import PasswordHash

passwords = PasswordHash.recommended()
saved = passwords.hash("practice-only")
assert saved.startswith("$argon2id$")
assert passwords.verify("practice-only", saved)
assert not passwords.verify("other", saved)
```

Lección: [Hash de contraseñas](../../modules/m06/password-hashing/README.es.md)

## jwt.encode and jwt.decode

Firma y verifica un token con la biblioteca PyJWT. Fija siempre los algoritmos aceptados y exige la expiración.

Firma:

```text
decode(jwt, key, algorithms=..., options=...)
```

```python
import secrets
from datetime import datetime, timedelta, timezone

import jwt
import pytest

key = secrets.token_urlsafe(32)
now = datetime.now(timezone.utc)
token = jwt.encode({"sub": "ana", "exp": now + timedelta(minutes=5)}, key, algorithm="HS256")
assert jwt.decode(token, key, algorithms=["HS256"], options={"require": ["exp"]})["sub"] == "ana"
expired = jwt.encode({"sub": "ana", "exp": now - timedelta(minutes=5)}, key, algorithm="HS256")
with pytest.raises(jwt.ExpiredSignatureError):
    jwt.decode(expired, key, algorithms=["HS256"])
```

Lección: [Emitir y validar tokens](../../modules/m06/tokens/README.es.md)

## secrets

Crea claves aleatorias y las compara en tiempo constante. No uses el módulo `random` para seguridad.

Firma:

```text
token_urlsafe(nbytes)
```

```python
import secrets

key = secrets.token_urlsafe(32)
assert len(key) == 43
assert secrets.compare_digest(key, key)
```

Lección: [Secretos, límites de tasa y hardening](../../modules/m06/secrets-and-hardening/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Excepciones y manejadores](../exceptions-and-handlers/README.es.md) · [Siguiente: Opciones de aplicación y router](../app-and-router-options/README.es.md)
