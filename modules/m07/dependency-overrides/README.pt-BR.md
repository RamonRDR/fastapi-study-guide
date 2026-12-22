# Sobrescrita de dependências

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Substituir dependências nos testes com dependency_overrides

## Pré-requisitos

[Testando com TestClient](../test-client/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Algumas dependências são ruins para testes: um serviço externo é lento e pode falhar, e a data muda todo dia. `app.dependency_overrides` é um dicionário que as substitui só nos testes. A chave é a função original, e o valor é outra função.

A aplicação não muda. Essa é uma vantagem de receber as coisas com `Depends` em vez de criá-las dentro da rota.

Um fake é um objeto pequeno com os mesmos métodos. Ele pode dar uma resposta fixa, falhar quando pedido e lembrar as chamadas. Com ele, você testa a falha do fornecedor sem esperar uma falha real.

## Exemplos

A aplicação de cotações precisa de um fornecedor e da data de hoje. Os testes substituem os dois:

O exemplo é o arquivo `inventory-service/steps/m07/examples/test_quotes.py`:

```python
from datetime import date

import pytest
from fastapi.testclient import TestClient
from quotes_app import SupplierUnavailable, app, get_supplier, get_today


class FakeSupplier:
    def __init__(self, cost=None):
        self.cost = cost
        self.asked = []

    def cost_cents(self, sku):
        self.asked.append(sku)
        if self.cost is None:
            raise SupplierUnavailable
        return self.cost


@pytest.fixture
def client():
    app.dependency_overrides[get_today] = lambda: date(2030, 1, 31)
    with TestClient(app) as client:
        yield client
    app.dependency_overrides.clear()


def test_quote_uses_the_supplier_cost(client):
    supplier = FakeSupplier(cost=610)
    app.dependency_overrides[get_supplier] = lambda: supplier
    assert client.get("/quotes/CBL-001").json() == {"sku": "CBL-001", "cost_cents": 610, "date": "2030-01-31"}
    assert supplier.asked == ["CBL-001"]


def test_supplier_failure_becomes_503(client):
    app.dependency_overrides[get_supplier] = lambda: FakeSupplier()
    response = client.get("/quotes/CBL-001")
    assert (response.status_code, response.json()) == (503, {"detail": "The supplier is not available."})


def test_overrides_were_removed():
    assert app.dependency_overrides == {}
```

`inventory-service/steps/m07/examples/quotes_app.py`:

```python
from datetime import date
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException

app = FastAPI(title="Quotes")


class SupplierUnavailable(Exception):
    pass


class SupplierClient:
    def cost_cents(self, sku: str) -> int:
        raise SupplierUnavailable("The real supplier is not available in this practice.")


def get_supplier() -> SupplierClient:
    return SupplierClient()


def get_today() -> date:
    return date.today()


@app.get("/quotes/{sku}")
def quote(sku: str, supplier: Annotated[SupplierClient, Depends(get_supplier)],
          today: Annotated[date, Depends(get_today)]):
    try:
        cost = supplier.cost_cents(sku)
    except SupplierUnavailable:
        raise HTTPException(503, "The supplier is not available.") from None
    return {"sku": sku, "cost_cents": cost, "date": today}
```

Execute os testes. Nenhum servidor é necessário. A saída está abaixo do comando; o pytest também mostra o tempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_quotes.py
```

```text
... [100%]
3 passed
```

## Resultados esperados

O primeiro teste recebeu o custo do fake e uma data fixa. O segundo simulou a falha e confirmou o 503. O terceiro confirma que nada ficou para trás para outros testes.

## Erros comuns

Usar como chave o resultado da função, `get_supplier()`: use a função sem chamá-la. Esquecer de limpar: outro arquivo passa a usar o seu fake; a fixture limpa depois do `yield`, mesmo quando o teste falha. Um fake que não se comporta como o objeto real: mantenha-o pequeno e compare os métodos dele com os do real.

## Segurança

Sem a substituição, um teste poderia cobrar um cartão ou enviar uma mensagem. Prefira uma dependência real que falha por padrão no desenvolvimento, como neste exemplo, e nunca deixe um override no código da aplicação.

## Atividade guiada

Trabalhe na pasta `inventory-service/steps/m07/start`. A aplicação está em `main.py` e tem um erro plantado; não o corrija antes que um teste o encontre. Escreva os seus testes em `test_inventory.py`, que já tem o primeiro, e execute-os com este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Substitua `get_role` por uma função que retorna "viewer" e teste que uma saída responde 403 e que GET /products/cable agora responde 422, porque a identidade passa e a validação aparece. Essas duas requisições não chegam ao banco, que é o assunto da próxima lição. Limpe os overrides com uma fixture.

## Resumo

Substitua a dependência pela função dela, use um fake pequeno e limpe depois.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testando com TestClient](../test-client/README.pt-BR.md) · [Próxima: Testando com um banco isolado](../database-tests/README.pt-BR.md)
