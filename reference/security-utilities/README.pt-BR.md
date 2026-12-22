# Utilitários de segurança

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Utilitários de segurança por finalidade, assinatura, exemplo e a lição que ensina o assunto

## Como usar esta página

Cada entrada tem a finalidade, uma assinatura com as opções mais úteis, um exemplo e a lição que ensina o assunto. Os exemplos são completos: copie um para um arquivo e execute-o. Quando nada é impresso, todo `assert` é verdadeiro. Uma função cujo nome começa com `test_` roda com `python -m pytest`.

## OAuth2PasswordBearer

Lê o token do header `Authorization: Bearer`. Ele só extrai o texto: você ainda precisa verificar o token.

Assinatura:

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

Lição: [O fluxo OAuth2 password](../../modules/m06/oauth2-password-flow/README.pt-BR.md)

## OAuth2PasswordRequestForm

Lê o formulário de login: `username`, `password` e a lista `scopes`. Ele não confere a senha.

Assinatura:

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

Lição: [O fluxo OAuth2 password](../../modules/m06/oauth2-password-flow/README.pt-BR.md)

## Security and SecurityScopes

Como o Depends, mas com os scopes que a rota exige. A dependência os recebe em `SecurityScopes`.

Assinatura:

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

Lição: [Scopes e autorização por papéis](../../modules/m06/scopes-and-roles/README.pt-BR.md)

## APIKeyHeader

Lê uma chave de um header e a documenta. Compare a chave com `secrets.compare_digest`.

Assinatura:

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

Lição: [API keys e headers de segurança](../../modules/m06/api-keys-and-security-headers/README.pt-BR.md)

## HTTPBearer

Lê um bearer token que vem de outro sistema, quando a sua API não tem rota de login.

Assinatura:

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

Só nesta referência. Lição relacionada: [A dependência do usuário atual](../../modules/m06/current-user/README.pt-BR.md)

## HTTPBasic

Lê usuário e senha enviados em cada requisição. Eles são só codificados, não cifrados, então o HTTPS é obrigatório.

Assinatura:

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

Só nesta referência. Lição relacionada: [Fundamentos de segurança para APIs](../../modules/m06/security-fundamentals/README.pt-BR.md)

## PasswordHash

Cria e verifica hashes Argon2 com a biblioteca pwdlib. A mesma senha dá um hash diferente a cada vez.

Assinatura:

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

Lição: [Hash de senhas](../../modules/m06/password-hashing/README.pt-BR.md)

## jwt.encode and jwt.decode

Assina e verifica um token com a biblioteca PyJWT. Sempre fixe os algoritmos aceitos e exija a expiração.

Assinatura:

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

Lição: [Emitindo e validando tokens](../../modules/m06/tokens/README.pt-BR.md)

## secrets

Cria chaves aleatórias e as compara em tempo constante. Não use o módulo `random` para segurança.

Assinatura:

```text
token_urlsafe(nbytes)
```

```python
import secrets

key = secrets.token_urlsafe(32)
assert len(key) == 43
assert secrets.compare_digest(key, key)
```

Lição: [Segredos, limites de taxa e hardening](../../modules/m06/secrets-and-hardening/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Exceções e handlers](../exceptions-and-handlers/README.pt-BR.md) · [Próxima: Opções de aplicação e router](../app-and-router-options/README.pt-BR.md)
