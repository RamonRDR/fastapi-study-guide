# Ordem de rotas, conflitos e semântica dos métodos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ordenar rotas para evitar conflitos e manter a semântica HTTP de cada método

## Pré-requisitos

[Lendo headers e cookies](../headers-and-cookies/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

O FastAPI testa as rotas na ordem em que você as declarou, e a primeira que combina responde. Um path como /products/{sku} também combina com /products/latest, porque latest é um texto válido para `sku`. Por isso, paths fixos vêm antes dos variáveis.

Os métodos também têm regras compartilhadas. GET é seguro: não muda dados. GET, PUT e DELETE são idempotentes: repetir a mesma requisição deixa o servidor no mesmo estado que enviá-la uma vez. O POST não tem essa garantia.

Isso importa quando a rede falha. Um cliente que não recebeu a resposta pode repetir um PUT sem medo; repetir um POST pode criar uma duplicata ou somar duas vezes.

## Exemplos

O mesmo conflito na ordem errada e na certa, mais um PUT e um POST para repetir:

O exemplo é o arquivo `inventory-service/steps/m01/examples/route_order_and_methods.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="Route order")
stock = {"CBL-001": 120}


# Wrong order: the first route also matches /drafts/latest.
@app.get("/drafts/{name}")
def read_draft(name: str):
    return {"route": "read_draft", "name": name}


@app.get("/drafts/latest")
def latest_draft():
    return {"route": "latest_draft"}


# Right order: the fixed path comes first.
@app.get("/products/latest")
def latest_product():
    return {"route": "latest_product"}


@app.get("/products/{sku}")
def read_product(sku: str):
    return {"route": "read_product", "sku": sku}


@app.put("/stock/{sku}")
def set_stock(sku: str, quantity: int):
    stock[sku] = quantity
    return {"sku": sku, "quantity": stock[sku]}


@app.post("/stock/{sku}/arrivals")
def add_arrival(sku: str, quantity: int):
    stock[sku] = stock.get(sku, 0) + quantity
    return {"sku": sku, "quantity": stock[sku]}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn route_order_and_methods:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/drafts/latest
curl http://127.0.0.1:8000/products/latest
curl http://127.0.0.1:8000/products/CBL-001
curl -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=50"
curl -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=50"
curl -X POST "http://127.0.0.1:8000/stock/CBL-001/arrivals?quantity=50"
curl -X POST "http://127.0.0.1:8000/stock/CBL-001/arrivals?quantity=50"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"route":"read_draft","name":"latest"}

200 application/json
{"route":"latest_product"}

200 application/json
{"route":"read_product","sku":"CBL-001"}

200 application/json
{"sku":"CBL-001","quantity":50}

200 application/json
{"sku":"CBL-001","quantity":50}

200 application/json
{"sku":"CBL-001","quantity":100}

200 application/json
{"sku":"CBL-001","quantity":150}
```

Para /drafts/latest, quem respondeu foi `read_draft`, com o nome latest, e a função correta nunca foi executada. Com os produtos, cada rota recebeu a sua requisição. O PUT repetido terminou em 50 nas duas vezes, enquanto o POST repetido somou 50 duas vezes.

## Erros comuns

A rota específica responde 422 ou retorna outro recurso: uma rota variável acima dela ficou com a requisição. Achar que idempotente significa o mesmo status: um DELETE repetido pode responder 404, e o estado continua o mesmo. Um PUT que soma em vez de substituir: ele quebra a promessa, então use POST.

## Segurança

Uma rota escondida por outra não gera aviso ao iniciar. Quando uma rota tem regras próprias, como uma conferência de permissão, teste-a com uma requisição real para ter certeza de que é ela quem responde.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m01/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Adicione GET /products/cheapest, que retorna o produto de menor preço, na posição certa. Depois faça produtos desconhecidos responderem 404 e um SKU repetido em POST /products responder 409, com `raise HTTPException(404, "Product not found.")` e `raise HTTPException(409, "This SKU already exists.")`. O módulo sobre erros explica essa classe em detalhes.

Para comparar com a referência, pare o seu servidor e execute a solução:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/solution --host 127.0.0.1 --port 8000
```

Envie estas requisições:

```bash
curl "http://127.0.0.1:8000/products?category=cables"
curl http://127.0.0.1:8000/products/cheapest
curl http://127.0.0.1:8000/products/LMP-001 -H "X-Request-ID: abc-123"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/new-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/new-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/bad-sku.json"
curl -i -X DELETE http://127.0.0.1:8000/products/CBL-002
curl -i http://127.0.0.1:8000/products/CBL-002
```

As respostas, na ordem:

```text
200 application/json
[{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":120}]

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":120}

200 application/json
{"sku":"LMP-001","name":"Desk lamp","category":"lighting","priceCents":8990,"quantity":15,"requestId":"abc-123"}

201 application/json
{"name":"HDMI cable 2 m","category":"cables","priceCents":2490,"quantity":40,"sku":"CBL-002"}

409 application/json
{"detail":"This SKU already exists."}

422 application/json
{"detail":[{"type":"string_pattern_mismatch","loc":["body","sku"],"msg":"String should match pattern '^[A-Z]{3}-[0-9]{3}$'","input":"cbl-2","ctx":{"pattern":"^[A-Z]{3}-[0-9]{3}$"}}]}

204 application/json

404 application/json
{"detail":"Product not found."}
```

## Resumo

Declare paths fixos antes dos variáveis, mantenha o GET sem efeitos colaterais e o PUT e o DELETE seguros para repetir.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Lendo headers e cookies](../headers-and-cookies/README.pt-BR.md)
