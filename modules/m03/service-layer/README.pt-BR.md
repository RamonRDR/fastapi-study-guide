# Separando rotas, serviços e repositórios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Tirar as regras de negócio das path operations e levá-las para serviços testáveis

## Pré-requisitos

[Lifespan: inicialização e encerramento](../lifespan/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma rota que lê a requisição, aplica regras, grava dados e monta a resposta é difícil de testar e de reaproveitar. A divisão comum tem três partes.

A rota traduz o HTTP: recebe dados e escolhe o status. O serviço tem as regras de negócio e não sabe que HTTP existe. O repositório guarda e lê, sem regras.

As partes conversam em Python comum. O serviço lança suas próprias exceções, como `NotEnoughStock`, e a rota decide que essa significa 409.

## Exemplos

Retirar unidades do estoque, com a regra no serviço:

O exemplo é o arquivo `inventory-service/steps/m03/examples/service_layer.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query

app = FastAPI(title="Service layer")


class StockRepository:
    """Only stores and reads. No rules here."""

    def __init__(self):
        self.rows = {"CBL-001": 5}

    def get(self, sku: str) -> int | None:
        return self.rows.get(sku)

    def save(self, sku: str, quantity: int) -> None:
        self.rows[sku] = quantity


class NotEnoughStock(Exception):
    pass


class StockService:
    """Business rules. Knows nothing about HTTP."""

    def __init__(self, repository: StockRepository):
        self.repository = repository

    def take(self, sku: str, quantity: int) -> int:
        if quantity < 1:
            raise ValueError("The quantity must be positive.")
        current = self.repository.get(sku) or 0
        if quantity > current:
            raise NotEnoughStock(f"Only {current} left.")
        self.repository.save(sku, current - quantity)
        return current - quantity


repository = StockRepository()


def get_service() -> StockService:
    return StockService(repository)


@app.post("/stock/{sku}/take")
def take_stock(
    sku: str,
    quantity: Annotated[int, Query(ge=1)],
    service: Annotated[StockService, Depends(get_service)],
):
    try:
        return {"sku": sku, "left": service.take(sku, quantity)}
    except NotEnoughStock as error:
        raise HTTPException(409, str(error)) from error
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn service_layer:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -X POST "http://127.0.0.1:8000/stock/CBL-001/take?quantity=3"
curl -i -X POST "http://127.0.0.1:8000/stock/CBL-001/take?quantity=3"
curl -i -X POST "http://127.0.0.1:8000/stock/CBL-001/take?quantity=-3"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"sku":"CBL-001","left":2}

409 application/json
{"detail":"Only 2 left."}

422 application/json
{"detail":[{"type":"greater_than_equal","loc":["query","quantity"],"msg":"Input should be greater than or equal to 1","input":"-3","ctx":{"ge":1}}]}
```

A quantidade negativa para na rota, com 422, e o serviço a confere de novo, porque quem o chama pode não ser uma rota. A regra que impede estoque negativo pode ser testada criando um `StockService` com um repositório, sem nenhum servidor. O mesmo serviço poderia ser usado por um comando ou por uma tarefa agendada.

## Erros comuns

Lançar HTTPException no serviço: ele fica preso à web. Um repositório que decide quem pode comprar: as regras se espalham. Três camadas para uma aplicação com duas rotas simples: a divisão tem um custo, então faça-a quando houver regras a proteger.

## Segurança

Coloque no serviço, e não só na rota, as regras que protegem dados. Outra rota ou tarefa que use o mesmo serviço ganha a mesma proteção.

## Atividade guiada

Trabalhe na pasta `inventory-service/steps/m03/start/inventory`, que você criou na atividade da lição sobre routers. Execute a aplicação com este comando e reinicie-a depois de cada mudança:

```bash
python -m uvicorn inventory.main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Termine a divisão do seu projeto: mova as regras de produto não encontrado e de SKU repetido para um `ProductService` e deixe as rotas traduzirem as exceções dele para 404 e 409. A solução de referência fica assim:

```text
solution/inventory/
  main.py          application, lifespan and routers
  products.py      routes of /products
  dependencies.py  what the routes ask for
  service.py       rules
  repository.py    data
  models.py        Pydantic models
  settings.py      environment variables
```

Para comparar com a referência, pare o seu servidor e execute a solução:

```bash
python -m uvicorn inventory.main:app --app-dir inventory-service/steps/m03/solution --host 127.0.0.1 --port 8000
```

Envie estas requisições:

```bash
curl "http://127.0.0.1:8000/products?limit=1&offset=1"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m03/requests/new-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m03/requests/new-product.json"
curl -i http://127.0.0.1:8000/products/ZZZ-999
```

As respostas, na ordem:

```text
200 application/json
[{"sku":"LMP-001","name":"Desk lamp","quantity":15}]

201 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":40}

409 application/json
{"detail":"This SKU already exists."}

404 application/json
{"detail":"Product not found."}
```

## Resumo

Rotas falam HTTP, serviços guardam as regras e repositórios guardam os dados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Lifespan: inicialização e encerramento](../lifespan/README.pt-BR.md)
