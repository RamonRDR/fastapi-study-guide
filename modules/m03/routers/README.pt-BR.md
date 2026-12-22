# Organizando com APIRouter

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Dividir o serviço em routers com prefixos, tags e dependências compartilhadas

## Pré-requisitos

[Subdependências, cache e aliases com Annotated](../sub-dependencies/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Quando o arquivo cresce, agrupe as rotas por assunto. Um `APIRouter` funciona como a aplicação, mas não faz nada sozinho: a aplicação o inclui com `include_router`.

O router guarda o que suas rotas compartilham: `prefix` para o começo do path, `tags` para o agrupamento na documentação e `dependencies` para conferências cujo resultado nenhuma rota precisa receber.

`include_router` pode acrescentar outro prefixo. No exemplo, as rotas de depósitos ficam em /admin, e o arquivo delas não sabe disso.

## Exemplos

Uma aplicação em três arquivos, dentro da pasta `routers_app`:

O exemplo é o arquivo `inventory-service/steps/m03/examples/routers_app/main.py`:

```python
from fastapi import FastAPI

from routers_app import products, warehouses

app = FastAPI(title="Routers")
app.include_router(products.router)
app.include_router(warehouses.router, prefix="/admin")
```

`inventory-service/steps/m03/examples/routers_app/products.py`:

```python
from fastapi import APIRouter

router = APIRouter(prefix="/products", tags=["products"])


@router.get("")
def list_products():
    return ["CBL-001", "LMP-001"]


@router.get("/{sku}")
def read_product(sku: str):
    return {"sku": sku}
```

`inventory-service/steps/m03/examples/routers_app/warehouses.py`:

```python
from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException


def require_practice_header(x_practice: Annotated[str | None, Header()] = None):
    if x_practice != "yes":
        raise HTTPException(400, "Send the X-Practice header with the value yes.")


router = APIRouter(prefix="/warehouses", tags=["warehouses"], dependencies=[Depends(require_practice_header)])


@router.get("")
def list_warehouses():
    return [{"id": 1, "city": "Recife"}]
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn routers_app.main:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/products
curl http://127.0.0.1:8000/products/CBL-001
curl -i http://127.0.0.1:8000/admin/warehouses
curl http://127.0.0.1:8000/admin/warehouses -H "X-Practice: yes"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
["CBL-001","LMP-001"]

200 application/json
{"sku":"CBL-001"}

400 application/json
{"detail":"Send the X-Practice header with the value yes."}

200 application/json
[{"id":1,"city":"Recife"}]
```

Os produtos ficaram no path do seu router. Os depósitos receberam os dois prefixos, e a conferência em `dependencies` recusou a requisição sem o header antes de a rota ser executada.

## Erros comuns

Rota não encontrada depois da divisão: o router não foi incluído, ou o prefixo foi repetido no decorator. Um path que termina com barra em um lugar e sem barra em outro: o FastAPI redireciona, o que confunde os clientes, então escolha uma forma. Um import circular: um router não deve importar o arquivo que cria a aplicação.

## Segurança

Uma dependência no router protege todas as suas rotas, inclusive as futuras. É mais seguro do que lembrar da conferência em cada função. O header deste exemplo é só para praticar e não é autenticação.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m03/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Na pasta start, crie uma pasta `inventory`, com `main.py` e `products.py`. Mova as rotas de produtos para um `APIRouter` e inclua-o. A partir daqui, execute `inventory.main:app` no lugar de `main:app` no comando.

## Resumo

Um router por assunto, com seu prefixo, tags e dependências, e uma aplicação que só monta as partes.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Subdependências, cache e aliases com Annotated](../sub-dependencies/README.pt-BR.md) · [Próxima: Configurações e variáveis de ambiente](../settings/README.pt-BR.md)
