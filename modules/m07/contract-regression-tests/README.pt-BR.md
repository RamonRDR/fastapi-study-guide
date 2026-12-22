# Testes de contrato e de regressão

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar respostas e o documento OpenAPI com casos esperados fixos

## Pré-requisitos

[Fixtures, factories e dados fictícios](../fixtures-and-factories/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma regressão é algo que funcionava e parou de funcionar. Um teste de contrato compara a aplicação com um arquivo de casos esperados, revisado por uma pessoa e guardado no Git. Uma mudança no arquivo aparece na revisão, e assim a mudança do contrato vira uma decisão.

Há duas partes. Casos fixos comparam o status e o corpo de requisições reais. A comparação do OpenAPI encontra uma rota removida, um parâmetro obrigatório novo ou um campo renomeado.

O documento OpenAPI completo muda a cada descrição nova ou versão de biblioteca. Compare um resumo com aquilo de que os clientes dependem: operações, parâmetros, status e campos.

## Exemplos

A aplicação é `reorder_app.py`, da primeira lição deste módulo. Os casos esperados estão em `contract.json`:

O exemplo é o arquivo `inventory-service/steps/m07/examples/test_contract.py`:

```python
import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from reorder_app import app

client = TestClient(app)
EXPECTED = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", EXPECTED["responses"], ids=lambda case: case["path"])
def test_fixed_responses(case):
    response = client.get(case["path"])
    assert (response.status_code, response.json()) == (case["status"], case["body"])


def summarize(document):
    """Only what clients depend on, so that a new description does not break the test."""
    return {
        "operations": {f"{method.upper()} {path}": {
            "parameters": {p["name"]: [p["required"], p["schema"]["type"]] for p in operation.get("parameters", [])},
            "statuses": sorted(operation["responses"]),
        } for path, operations in document["paths"].items() for method, operation in operations.items()},
        "models": {name: sorted(document["components"]["schemas"][name]["properties"]) for name in ["ReorderOut"]},
    }


def test_openapi_did_not_change():
    assert summarize(client.get("/openapi.json").json()) == EXPECTED["openapi"]
```

`inventory-service/steps/m07/examples/contract.json`:

```json
{
  "responses": [
    {
      "path": "/reorder?quantity=5&minimum=30",
      "status": 200,
      "body": {"quantity_to_order": 30}
    },
    {
      "path": "/reorder?quantity=29&minimum=30&pack_size=4",
      "status": 200,
      "body": {"quantity_to_order": 4}
    }
  ],
  "openapi": {
    "operations": {
      "GET /reorder": {
        "parameters": {"quantity": [true, "integer"], "minimum": [true, "integer"], "pack_size": [false, "integer"]},
        "statuses": ["200", "422"]
      }
    },
    "models": {"ReorderOut": ["quantity_to_order"]}
  }
}
```

Execute os testes. Nenhum servidor é necessário. A saída está abaixo do comando; o pytest também mostra o tempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_contract.py
```

```text
... [100%]
3 passed
```

## Resultados esperados

Os três testes passaram, então a aplicação ainda responde como o arquivo diz. Renomeie `quantity_to_order` no modelo e na função, e os testes mostram exatamente o que os clientes perderiam.

## Erros comuns

Gerar o arquivo esperado a partir da aplicação e aceitar sem ler: o teste passa a proteger o erro. Colocar datas ou valores aleatórios nos casos: eles nunca coincidem. Um arquivo com centenas de casos: escolha poucos, com um motivo para cada um.

## Segurança

O arquivo esperado é público junto com o repositório, então deve ter só dados fictícios. Um teste de contrato não diz se o comportamento é bom; diz que ele mudou.

## Atividade guiada

Trabalhe na pasta `inventory-service/steps/m07/start`. A aplicação está em `main.py` e tem um erro plantado; não o corrija antes que um teste o encontre. Escreva os seus testes em `test_inventory.py`, que já tem o primeiro, e execute-os com este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Escreva um teste que compara os caminhos e os métodos de `main.py` com um dicionário fixo, e outro para os campos obrigatórios de `ProductOut`. Depois adicione um parâmetro opcional a uma rota: decida se o teste deveria falhar.

Para comparar com a referência, leia a pasta `solution` e execute os testes dela:

```bash
python -m pytest -q inventory-service/steps/m07/solution
```

```text
........... [100%]
11 passed
```

## Resumo

Guarde o contrato esperado em um arquivo revisado e compare aquilo de que os clientes dependem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Fixtures, factories e dados fictícios](../fixtures-and-factories/README.pt-BR.md)
