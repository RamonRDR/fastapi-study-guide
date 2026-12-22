# Uma estratégia de testes para APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher o que testar nos níveis de unidade, de API e de contrato

## Pré-requisitos

[Segredos, limites de taxa e hardening](../../m06/secrets-and-hardening/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Testes dão confiança para mudar o código. Cada nível responde a uma pergunta diferente. Um teste de unidade confere uma regra sem HTTP: é rápido e pode cobrir muitos casos. Um teste de API envia uma requisição e confere a rota, a validação e a resposta juntas. Um teste de contrato confere aquilo de que os clientes dependem: nomes, tipos e status.

Coloque muitos casos no nível em que eles são baratos. Teste a regra com muitos valores no nível de unidade e use poucos testes de API para confirmar que a rota chama a regra. Não repita todos os valores nos dois.

O pytest encontra os arquivos que começam com `test_` e executa as funções que começam com `test_`. Um teste é um `assert` normal. `parametrize` executa o mesmo teste com vários valores.

## Exemplos

Os três níveis de uma aplicação pequena, em um arquivo:

O exemplo é o arquivo `inventory-service/steps/m07/examples/test_strategy.py`:

```python
import pytest
from fastapi.testclient import TestClient
from reorder_app import app, quantity_to_order

client = TestClient(app)


# Unit level: many cases of the rule, without HTTP.
@pytest.mark.parametrize(("quantity", "minimum", "expected"), [(50, 30, 0), (30, 30, 0), (29, 30, 10), (5, 30, 30)])
def test_rule(quantity, minimum, expected):
    assert quantity_to_order(quantity, minimum, pack_size=10) == expected


# API level: one success and one refusal, to check the wiring and the validation.
def test_endpoint():
    response = client.get("/reorder", params={"quantity": 5, "minimum": 30})
    assert (response.status_code, response.json()) == (200, {"quantity_to_order": 30})


def test_negative_quantity_is_refused():
    assert client.get("/reorder", params={"quantity": -1, "minimum": 30}).status_code == 422


# Contract level: the names and types that clients depend on.
def test_contract():
    schema = client.get("/openapi.json").json()["components"]["schemas"]["ReorderOut"]
    assert schema["required"] == ["quantity_to_order"]
    assert schema["properties"]["quantity_to_order"]["type"] == "integer"
```

`inventory-service/steps/m07/examples/reorder_app.py`:

```python
from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="Reorder")


class ReorderOut(BaseModel):
    quantity_to_order: int


def quantity_to_order(quantity: int, minimum: int, pack_size: int) -> int:
    """Whole packs needed to reach the minimum again."""
    missing = max(minimum - quantity, 0)
    return -(-missing // pack_size) * pack_size


@app.get("/reorder")
def reorder(quantity: Annotated[int, Query(ge=0)], minimum: Annotated[int, Query(ge=0)],
            pack_size: Annotated[int, Query(ge=1)] = 10) -> ReorderOut:
    return ReorderOut(quantity_to_order=quantity_to_order(quantity, minimum, pack_size))
```

Execute os testes. Nenhum servidor é necessário. A saída está abaixo do comando; o pytest também mostra o tempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_strategy.py
```

```text
....... [100%]
7 passed
```

## Resultados esperados

Sete pontos são sete testes: quatro casos da regra, dois do endpoint e um do contrato. Os valores em volta do mínimo, 30 e 29, são os mais úteis, porque os erros moram nos limites.

## Erros comuns

Testar só o caminho feliz: teste também as recusas. Testar como o código foi escrito, e não o que ele faz: o teste quebra a cada refatoração. Buscar 100% de cobertura: uma linha que rodou não é uma linha conferida. Um teste que nunca falhou: quebre o código uma vez para vê-lo falhar.

## Segurança

Testes não devem alcançar a produção: nenhum banco real, nenhum serviço real, nenhum dado real. Use nomes e valores inventados.

## Atividade guiada

Trabalhe na pasta `inventory-service/steps/m07/start`. A aplicação está em `main.py` e tem um erro plantado; não o corrija antes que um teste o encontre. Escreva os seus testes em `test_inventory.py`, que já tem o primeiro, e execute-os com este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

A função `remaining` calcula o estoque depois de uma saída. Teste-a no nível de unidade com valores em volta do limite, inclusive uma saída que leva tudo. Leia a descrição dela para saber o que se espera. Um dos seus testes deve falhar: esse é o erro plantado. Corrija-o e veja o teste passar.

## Resumo

Muitos casos no nível de unidade, poucos na API, e o contrato para o que os clientes veem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Testando com TestClient](../test-client/README.pt-BR.md)
