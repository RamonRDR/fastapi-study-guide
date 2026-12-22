# Como o FastAPI gera o OpenAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Acompanhar como rotas, modelos e parâmetros viram o documento OpenAPI 3.1

## Pré-requisitos

[Workers, concorrência e limites](../../m08/workers-and-concurrency/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

O OpenAPI é um documento padrão que descreve uma API HTTP: caminhos, parâmetros, corpos, respostas e segurança. O FastAPI o cria a partir do seu código, na versão 3.1, e o serve em `/openapi.json`. As páginas `/docs` e `/redoc` só leem esse documento.

Cada parte tem uma origem. O decorator dá o caminho e o método. A função dá o nome da operação e, com a docstring, a descrição. Os tipos dos parâmetros e os limites deles viram JSON Schema, e o tipo de retorno vira o modelo da resposta.

Os modelos vão para `components/schemas`, e as operações apontam para eles com `$ref`. O documento é criado no primeiro uso e guardado na memória.

## Exemplos

A rota `/explained` mostra as principais partes do documento que o FastAPI criou para a outra rota:

O exemplo é o arquivo `inventory-service/steps/m09/examples/generation.py`:

```python
from typing import Annotated

from fastapi import FastAPI, Path, Query
from pydantic import BaseModel, Field

app = FastAPI(title="OpenAPI generation", version="1.0.0")


class StockOut(BaseModel):
    sku: str
    quantity: int = Field(ge=0, description="Units on the shelf.")


@app.get("/stock/{sku}")
def read_stock(sku: Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$")],
               reserve: Annotated[int, Query(ge=0)] = 0) -> StockOut:
    """Units available after the reserve."""
    return StockOut(sku=sku, quantity=max(120 - reserve, 0))


@app.get("/explained", include_in_schema=False)
def explain():
    document = app.openapi()
    operation = document["paths"]["/stock/{sku}"]["get"]
    return {
        "openapi": document["openapi"],
        "paths": list(document["paths"]),
        "operationId": operation["operationId"],
        "description": operation["description"],
        "parameters": operation["parameters"],
        "responses": list(operation["responses"]),
        "response_model": operation["responses"]["200"]["content"]["application/json"]["schema"],
        "StockOut": document["components"]["schemas"]["StockOut"],
    }
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn generation:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl "http://127.0.0.1:8000/stock/CBL-001?reserve=20"
curl http://127.0.0.1:8000/explained
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"sku":"CBL-001","quantity":100}

200 application/json
{"openapi":"3.1.0","paths":["/stock/{sku}"],"operationId":"read_stock_stock__sku__get","description":"Units available after the reserve.","parameters":[{"name":"sku","in":"path","required":true,"schema":{"type":"string","pattern":"^[A-Z]{3}-[0-9]{3}$","title":"Sku"}},{"name":"reserve","in":"query","required":false,"schema":{"type":"integer","minimum":0,"default":0,"title":"Reserve"}}],"responses":["200","422"],"response_model":{"$ref":"#/components/schemas/StockOut"},"StockOut":{"properties":{"sku":{"type":"string","title":"Sku"},"quantity":{"type":"integer","minimum":0.0,"title":"Quantity","description":"Units on the shelf."}},"type":"object","required":["sku","quantity"],"title":"StockOut"}}
```

O padrão do SKU, o mínimo e o valor padrão de `reserve` estão no documento sem nenhum texto extra. A resposta 422 foi adicionada automaticamente, porque há parâmetros a validar. `/explained` não aparece em `paths`, porque usa `include_in_schema=False`.

## Erros comuns

Escrever o documento à mão ao lado do código: os dois ficam diferentes. Uma rota sem tipo de retorno: a resposta aparece sem formato. Retornar um dicionário onde há um modelo: o documento não sabe nada sobre ele.

## Segurança

O documento mostra todas as rotas, também as que as pessoas não deveriam conhecer. `include_in_schema=False` só esconde a rota do documento: ela continua aberta, e só a autenticação a protege.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m09/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Abra http://127.0.0.1:8000/openapi.json no navegador, com a aplicação start. Encontre, para GET /products/{sku}, a origem de cada parte no código. Depois escreva o que um cliente não consegue descobrir lendo o documento.

## Resumo

O código é a fonte: tipos, limites e modelos viram o documento.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Documentando operações](../documenting-operations/README.pt-BR.md)
