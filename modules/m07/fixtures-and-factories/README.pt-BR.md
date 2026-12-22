# Fixtures, factories e dados fictícios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir fixtures e factories reutilizáveis que criam dados fictícios

## Pré-requisitos

[Testando autenticação e autorização](../testing-auth/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma fixture prepara algo de que os testes precisam. Um teste a pede escrevendo o nome dela como parâmetro, e o pytest a cria. O que vem depois do `yield` roda no fim e faz a limpeza. Uma fixture pode pedir outra.

Por padrão, cada teste recebe uma nova. `scope="module"` cria uma só para o arquivo, o que é bom para algo caro que não muda.

Uma factory é uma função que cria dados válidos, e o teste muda só o que importa para ele. Assim o teste diz do que trata, e um campo obrigatório novo é corrigido em um único lugar.

## Exemplos

As factories `make_item` e `make_order` criam pedidos fictícios:

O exemplo é o arquivo `inventory-service/steps/m07/examples/test_orders.py`:

```python
from itertools import count

import pytest
from fastapi.testclient import TestClient
from orders_app import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as client:
        yield client


@pytest.fixture
def make_item():
    numbers = count(1)

    def make(**changes):
        return {"sku": f"TST-{next(numbers):03}", "quantity": 1, "unit_price_cents": 1000} | changes

    return make


@pytest.fixture
def make_order(make_item):
    def make(**changes):
        return {"customer": "Fictional Store", "items": [make_item()]} | changes

    return make


def test_total(client, make_order, make_item):
    order = make_order(items=[make_item(quantity=3), make_item(unit_price_cents=250)])
    assert client.post("/order-totals", json=order).json() == {"total_cents": 3250}


def test_items_have_different_skus(make_item):
    assert [make_item()["sku"], make_item()["sku"]] == ["TST-001", "TST-002"]


@pytest.mark.parametrize("changes", [{"customer": ""}, {"items": []}])
def test_invalid_order(client, make_order, changes):
    assert client.post("/order-totals", json=make_order(**changes)).status_code == 422
```

`inventory-service/steps/m07/examples/orders_app.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Orders")


class Item(BaseModel):
    sku: str = Field(pattern=r"^[A-Z]{3}-[0-9]{3}$")
    quantity: int = Field(ge=1)
    unit_price_cents: int = Field(ge=0)


class Order(BaseModel):
    customer: str = Field(min_length=1)
    items: list[Item] = Field(min_length=1)


@app.post("/order-totals")
def total(order: Order):
    return {"total_cents": sum(item.quantity * item.unit_price_cents for item in order.items)}
```

Execute os testes. Nenhum servidor é necessário. A saída está abaixo do comando; o pytest também mostra o tempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_orders.py
```

```text
.... [100%]
4 passed
```

## Resultados esperados

No primeiro teste aparecem só a quantidade e o preço de 250, porque são eles que explicam o total: 3 × 1000 + 250. A numeração recomeça em cada teste, então os SKUs são sempre os mesmos.

## Erros comuns

Uma fixture que cria dez objetos para todos os testes: ninguém sabe qual importa. Valores aleatórios sem necessidade: uma falha não pode ser repetida; use um contador. Dados copiados da produção: eles levam informação pessoal; invente-os.

## Segurança

Uma fixture com escopo maior é dividida, então um teste que a muda afeta os próximos. Use-a só para coisas que não mudam.

## Atividade guiada

Trabalhe na pasta `inventory-service/steps/m07/start`. A aplicação está em `main.py` e tem um erro plantado; não o corrija antes que um teste o encontre. Escreva os seus testes em `test_inventory.py`, que já tem o primeiro, e execute-os com este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Mova `engine`, `client` e `bearer` para um arquivo `conftest.py` na pasta start: o pytest os entrega a todos os arquivos, sem import. Adicione uma factory `make_product` que salva um produto no banco de teste e use-a para encurtar os seus testes.

## Resumo

Fixtures preparam e limpam; factories criam dados válidos e mostram só o que importa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testando autenticação e autorização](../testing-auth/README.pt-BR.md) · [Próxima: Testes de contrato e de regressão](../contract-regression-tests/README.pt-BR.md)
