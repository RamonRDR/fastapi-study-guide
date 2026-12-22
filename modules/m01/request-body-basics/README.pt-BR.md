# Recebendo um corpo de requisição

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aceitar um corpo de requisição JSON e combiná-lo com parâmetros de path e de query

## Pré-requisitos

[Validando parâmetros com Path e Query](../parameter-validation/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

O GET envia seus dados na URL; para criar ou substituir algo, o cliente envia um corpo JSON. Você descreve esse corpo com uma classe que herda de `BaseModel`, do Pydantic.

O FastAPI olha cada argumento: se o nome está no path, é parâmetro de path; se o tipo é um modelo, é o corpo; se é um tipo simples, é parâmetro de query. Os três podem aparecer na mesma função.

Dentro da função você recebe um objeto, não um dicionário: use `entry.quantity`. O próximo módulo se aprofunda nos modelos.

## Exemplos

A rota combina o número do depósito no path, um parâmetro de query opcional e um corpo JSON.

O exemplo é o arquivo `inventory-service/steps/m01/examples/request_body_basics.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Request body")


class StockEntry(BaseModel):
    sku: str
    quantity: int
    note: str | None = None


@app.post("/warehouses/{warehouse_id}/entries")
def add_entry(warehouse_id: int, entry: StockEntry, dry_run: bool = False):
    return {"warehouseId": warehouse_id, "dryRun": dry_run, "entry": entry, "boxes": entry.quantity // 10}
```

O corpo da requisição está no arquivo `inventory-service/steps/m01/requests/entry.json`:

```json
{
  "sku": "CBL-001",
  "quantity": 25
}
```

O corpo da requisição está no arquivo `inventory-service/steps/m01/requests/entry-invalid.json`:

```json
{
  "sku": "CBL-001",
  "quantity": "many"
}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn request_body_basics:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -X POST "http://127.0.0.1:8000/warehouses/3/entries?dry_run=true" -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/entry.json"
curl -i -X POST http://127.0.0.1:8000/warehouses/3/entries -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/entry-invalid.json"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"warehouseId":3,"dryRun":true,"entry":{"sku":"CBL-001","quantity":25,"note":null},"boxes":2}

422 application/json
{"detail":[{"type":"int_parsing","loc":["body","quantity"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"many"}]}
```

O modelo preencheu `note` com null, porque o campo tem valor padrão. O segundo corpo tem texto onde se exige um número, então a resposta é 422 e `loc` começa com body.

## Erros comuns

Esquecer o header Content-Type: o curl envia o corpo como dados de formulário, e o FastAPI responde 422. O curl não encontra o arquivo: execute o comando na pasta do repositório. JSON com aspas simples ou vírgula depois do último campo: não é um JSON válido.

## Segurança

O modelo confere tipos, não intenções: uma quantidade de menos 500 ainda é um número inteiro. Trate tudo que vem no corpo como dado não confiável até ter regras para ele.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m01/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Crie dois modelos: `ProductData`, com name, category, priceCents e quantity (padrão 0), e `NewProduct`, que herda dele e acrescenta sku. Dê ao sku o mesmo formato do path, com `sku: str = Field(pattern=...)` e `Field` importado de `pydantic`; sem isso, você poderia criar um produto que nenhuma outra rota aceita. Depois adicione POST /products, que recebe um `NewProduct`, guarda `product.model_dump()` no dicionário e o retorna.

Para testar, use o arquivo `inventory-service/steps/m01/requests/new-product.json` como corpo.

## Resumo

Declare o corpo como um modelo do Pydantic, e o FastAPI lê o JSON, valida e entrega um objeto.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Validando parâmetros com Path e Query](../parameter-validation/README.pt-BR.md) · [Próxima: Escolhendo status codes](../status-codes/README.pt-BR.md)
