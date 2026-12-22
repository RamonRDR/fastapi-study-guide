# Testando autenticação e autorização

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Testar rotas protegidas para 401, 403 e acesso permitido

## Pré-requisitos

[Testando com um banco isolado](../database-tests/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Os testes de acesso devem provar as recusas. Para cada rota protegida, confira três resultados: 401 sem uma identidade válida, 403 com uma identidade sem permissão, e sucesso com a certa.

A identidade falha de vários modos: nenhum token, um texto inventado, um token expirado, um token assinado com outra chave, um usuário que não existe mais. `parametrize` coloca todos em uma tabela.

Crie tokens nos testes com uma função pequena, usando a chave do processo de teste. Nesses testes, não substitua a autenticação: é exatamente ela que você está conferindo. Substitua-a só em testes sobre outro assunto.

## Exemplos

As cinco formas de identidade inválida, uma tabela de permissões e um teste que olha todas as rotas:

O exemplo é o arquivo `inventory-service/steps/m07/examples/test_protected.py`:

```python
import secrets
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from fastapi.testclient import TestClient
from protected_app import SECRET_KEY, app

client = TestClient(app)


def bearer(username, minutes=5, key=SECRET_KEY):
    claims = {"sub": username, "exp": datetime.now(timezone.utc) + timedelta(minutes=minutes)}
    return {"Authorization": "Bearer " + jwt.encode(claims, key, algorithm="HS256")}


@pytest.mark.parametrize("headers", [
    pytest.param({}, id="no token"),
    pytest.param({"Authorization": "Bearer not-a-token"}, id="invented token"),
    pytest.param(bearer("ana", minutes=-1), id="expired token"),
    pytest.param(bearer("ana", key=secrets.token_urlsafe(32)), id="signed with another key"),
    pytest.param(bearer("carla"), id="unknown user"),
])
def test_without_a_valid_identity(headers):
    response = client.get("/stock", headers=headers)
    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Bearer"


@pytest.mark.parametrize(("username", "method", "path", "expected"), [
    ("bruno", "GET", "/stock", 200),
    ("bruno", "DELETE", "/stock/CBL-001", 403),
    ("ana", "GET", "/stock", 200),
    ("ana", "DELETE", "/stock/CBL-001", 204),
])
def test_permissions(username, method, path, expected):
    assert client.request(method, path, headers=bearer(username)).status_code == expected


def test_every_route_requires_a_token():
    public = [path for path, operations in app.openapi()["paths"].items()
              for operation in operations.values() if not operation.get("security")]
    assert public == []
```

`inventory-service/steps/m07/examples/protected_app.py`:

```python
import os
import secrets
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer

app = FastAPI(title="Protected stock")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
roles = {"ana": "manager", "bruno": "viewer"}


def get_role(token: Annotated[str, Depends(oauth2_scheme)]) -> str:
    try:
        claims = jwt.decode(token, SECRET_KEY, algorithms=["HS256"], options={"require": ["sub", "exp"]})
        return roles[claims["sub"]]
    except (jwt.InvalidTokenError, KeyError):
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": "Bearer"}) from None


@app.get("/stock")
def read_stock(role: Annotated[str, Depends(get_role)]):
    return {"CBL-001": 120}


@app.delete("/stock/{sku}", status_code=204)
def delete_stock(sku: str, role: Annotated[str, Depends(get_role)]):
    if role != "manager":
        raise HTTPException(403, "Not enough permissions.")
```

Execute os testes. Nenhum servidor é necessário. A saída está abaixo do comando; o pytest também mostra o tempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_protected.py
```

```text
.......... [100%]
10 passed
```

## Resultados esperados

Dez testes passaram. O último lê o documento OpenAPI e falha quando alguém adiciona uma rota sem proteção, antes mesmo que alguém escreva um teste para ela.

## Erros comuns

Testar só com o administrador: toda recusa passa sem ser testada. Esperar 403 sem token: aqui é 401. Uma lista de rotas públicas que cresce sem revisão: escreva as exceções no teste, uma a uma.

## Segurança

O teste de todas as rotas vê só as dependências de segurança que aparecem no OpenAPI. Ele confirma que a rota pede um token, não que a regra está certa; a tabela de permissões faz isso. Nunca use uma chave de produção ou um token real em testes.

## Atividade guiada

Trabalhe na pasta `inventory-service/steps/m07/start`. A aplicação está em `main.py` e tem um erro plantado; não o corrija antes que um teste o encontre. Escreva os seus testes em `test_inventory.py`, que já tem o primeiro, e execute-os com este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Escreva uma função `bearer(username, minutes)` e teste POST /products/CBL-001/exits: sem token, com um expirado, com Bruno e com Ana. Depois escreva o teste de todas as rotas, com `/health` como a única pública.

## Resumo

Prove o 401, o 403 e o sucesso, e proteja as rotas que ainda não existem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testando com um banco isolado](../database-tests/README.pt-BR.md) · [Próxima: Fixtures, factories e dados fictícios](../fixtures-and-factories/README.pt-BR.md)
