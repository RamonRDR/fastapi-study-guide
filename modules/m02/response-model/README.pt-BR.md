# Filtrando a saída com response_model

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar response_model e anotações de tipo de retorno para filtrar e documentar respostas

## Pré-requisitos

[Modelos separados de entrada e saída](../input-output-models/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

`response_model` no decorator diz como é a resposta. O FastAPI valida o que a função retornou, mantém só os campos declarados e usa o modelo na documentação.

Se a função já retorna uma instância desse modelo, a anotação de retorno, como `-> ProductRead`, faz o mesmo trabalho. Use `response_model` quando a função retorna outra coisa, como um dicionário ou um objeto do banco.

`response_model_exclude_none` remove os campos com null. A resposta fica menor, mas o cliente precisa lidar com campos que às vezes não existem.

## Exemplos

A mesma linha, retornada crua, filtrada, sem nulls e com o contrato quebrado:

O exemplo é o arquivo `inventory-service/steps/m02/examples/response_model.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Response model")
row = {"sku": "CBL-001", "name": "USB-C cable 1 m", "price_cents": 1290, "supplier_cost_cents": 700}


class ProductRead(BaseModel):
    sku: str
    name: str
    price_cents: int
    discount: int | None = None


@app.get("/raw")
def read_raw():
    return row


@app.get("/filtered", response_model=ProductRead)
def read_filtered():
    return row


@app.get("/compact", response_model=ProductRead, response_model_exclude_none=True)
def read_compact():
    return row


@app.get("/broken", response_model=ProductRead)
def read_broken():
    return {"sku": "CBL-001"}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn response_model:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/raw
curl http://127.0.0.1:8000/filtered
curl http://127.0.0.1:8000/compact
curl -i http://127.0.0.1:8000/broken
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290,"supplier_cost_cents":700}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290,"discount":null}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290}

500 text/plain
Internal Server Error
```

A rota crua vazou o custo do fornecedor; a filtrada não, e acrescentou `discount` com null. A última rota retornou dados incompletos, então o FastAPI se recusou a enviá-los e respondeu 500: o erro é do servidor, não do cliente.

## Erros comuns

Retornar um dicionário com a anotação de um modelo: o editor reclama, então prefira `response_model`. Ver 500 em uma rota que parece certa no código: leia o terminal do servidor, que mostra um ResponseValidationError. Esperar que o `response_model` proteja os logs: ele só filtra a resposta HTTP.

## Segurança

Declare a saída em toda rota que retorna dados guardados. Sem isso, uma nova coluna interna aparece na API no dia em que é criada.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m02/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Coloque `response_model=list[ProductRead]` em GET /products e `response_model=ProductRead` em GET /products/{sku} e em POST /products. Confirme que o custo do fornecedor sumiu das três.

## Resumo

O modelo de resposta é um contrato: filtra, valida e documenta o que sai do servidor.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Modelos separados de entrada e saída](../input-output-models/README.pt-BR.md) · [Próxima: Lendo erros de validação (422)](../validation-errors/README.pt-BR.md)
