# Scopes e autorização por papéis

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Restringir operações com scopes do OAuth2 e papéis e retornar 403 quando o acesso é negado

## Pré-requisitos

[A dependência do usuário atual](../current-user/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Estar logado não basta. Um papel descreve a pessoa, como viewer ou manager. Um scope descreve o que um token pode fazer, como `stock:write`. O cliente pede scopes no login, e o servidor concede só os que o papel permite.

`Security` funciona como `Depends` e acrescenta os scopes que a rota exige. `SecurityScopes` os leva à dependência, que compara. O FastAPI também mostra os scopes na documentação.

401 significa que o servidor não sabe quem está chamando: faça login. 403 significa que ele sabe, e a resposta é não: um novo login não ajuda.

## Exemplos

Ana é manager e Bruno é viewer. Os dois pedem os dois scopes:

Nos comandos, troque a palavra TOKEN pelo valor de `access_token` do último login.

O exemplo é o arquivo `inventory-service/steps/m06/examples/scopes_and_roles.py`:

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

Execute o exemplo em um terminal:

```bash
python -m uvicorn scopes_and_roles:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-bruno.txt"
curl http://127.0.0.1:8000/stock -H "Authorization: Bearer TOKEN"
curl -i -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=80" -H "Authorization: Bearer TOKEN"
curl -i -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=80"
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-ana.txt"
curl -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=80" -H "Authorization: Bearer TOKEN"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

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

Bruno recebeu só `stock:read`. Ele leu o estoque, e a mudança dele recebeu 403. A mesma mudança sem token recebeu 401. Ana recebeu os dois scopes e mudou a quantidade.

O seu token é um texto longo, diferente a cada login; aqui a palavra TOKEN está no lugar dele.

## Erros comuns

Conceder todo scope que o cliente pede: sempre cruze com o papel. Escrever `if user.role == ...` em cada rota: declare scopes e mantenha a regra em um lugar. Scopes separados por vírgulas: o padrão usa espaços.

## Segurança

Dê a cada token só o que a tarefa precisa. O exemplo lê o papel de novo em cada requisição, então quem perdeu o papel perde a permissão antes de o token expirar. Scopes não substituem a conferência do dono de cada objeto.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m06/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Adicione os scopes `stock:read` e `stock:write` e os papéis viewer e manager. GET /products exige leitura, e PUT exige escrita. Crie os tipos `StockReader` e `StockWriter`. Confirme os três resultados: 200, 403 e 401.

## Resumo

O papel limita o que pode ser concedido, o scope limita o token, e a negação é 403.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: A dependência do usuário atual](../current-user/README.pt-BR.md) · [Próxima: API keys e headers de segurança](../api-keys-and-security-headers/README.pt-BR.md)
