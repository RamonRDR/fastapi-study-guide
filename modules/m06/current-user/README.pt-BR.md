# A dependência do usuário atual

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Obter o usuário autenticado por meio de uma dependência e proteger rotas com ela

## Pré-requisitos

[Emitindo e validando tokens](../tokens/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

As rotas não deveriam saber de tokens. Uma cadeia de dependências faz o trabalho: `oauth2_scheme` pega o token, `get_current_user` o valida, carrega o usuário e o entrega à rota.

O tipo `CurrentUser` declara duas coisas de uma vez: esta rota exige login, e aqui está o usuário. Quando a rota não precisa do usuário, coloque a dependência no router ou no decorator, com `dependencies=[Depends(get_current_user)]`.

O usuário é carregado em cada requisição. Assim, uma conta desativada para de funcionar na hora, mesmo que o token dela não tenha expirado.

## Exemplos

O módulo `auth.py` concentra login e validação, e a aplicação só declara o que precisa:

Nos comandos, troque a palavra TOKEN pelo valor de `access_token` do último login.

O exemplo é o arquivo `inventory-service/steps/m06/examples/current_user.py`:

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

Execute o exemplo em um terminal:

```bash
python -m uvicorn current_user:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i http://127.0.0.1:8000/reports/stock
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-bruno.txt"
curl http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"
curl http://127.0.0.1:8000/reports/stock -H "Authorization: Bearer TOKEN"
curl -i -X DELETE http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"
curl -i http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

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

O relatório não tem parâmetro para o usuário, mas o router o protege. Depois que o usuário desativou a conta, o mesmo token, ainda dentro da validade, recebeu 401.

O seu token é um texto longo, diferente a cada login; aqui a palavra TOKEN está no lugar dele.

## Erros comuns

Ler o token de novo em cada rota: a regra ganha versões diferentes; use uma dependência. Proteger rota por rota e esquecer a nova: proteja o router. Confiar em um nome que vem no corpo ou na URL: a identidade vem só do token.

## Segurança

O login, o token inválido e a conta desativada dão o mesmo tipo de resposta, 401. Nunca retorne o próprio objeto `User`, porque ele leva o hash; a rota `/me` escolhe os campos.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m06/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Escreva `get_current_user` e o tipo `CurrentUser` em `security.py`. Proteja GET /products e PUT /products/{sku}/stock, e faça GET /me retornar o nome e o papel. GET /health continua pública.

## Resumo

Uma dependência transforma o token em usuário, e as rotas só a declaram.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Emitindo e validando tokens](../tokens/README.pt-BR.md) · [Próxima: Scopes e autorização por papéis](../scopes-and-roles/README.pt-BR.md)
