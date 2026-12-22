# Paginação, filtros e ordenação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Implementar paginação com limit e offset, filtros, ordenação e contagem total

## Pré-requisitos

[Headers de resposta e Location](../response-headers/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma lista que cresce precisa de páginas. Com `limit` e `offset`, o cliente diz quantos itens quer e quantos pular. A resposta traz os itens e também o `total`, para o cliente saber se há mais.

Os filtros vêm antes da contagem: `total` é o número de itens que passaram no filtro, não o tamanho da tabela.

A paginação só funciona com uma ordem fixa. Quando dois itens empatam, decide um segundo critério que nunca se repete, como o SKU. Um `Literal` limita as opções de ordenação às que você oferece.

## Exemplos

Os produtos são filtrados, ordenados, contados e cortados, nessa ordem:

O exemplo é o arquivo `inventory-service/steps/m04/examples/pagination.py`:

```python
from typing import Annotated, Literal

from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="Pagination")


class Product(BaseModel):
    sku: str
    category: str
    price_cents: int


class ProductPage(BaseModel):
    items: list[Product]
    total: int
    limit: int
    offset: int


products = [
    Product(sku="CBL-001", category="cables", price_cents=1290),
    Product(sku="CBL-002", category="cables", price_cents=2490),
    Product(sku="CBL-003", category="cables", price_cents=1290),
    Product(sku="LMP-001", category="lighting", price_cents=8990),
]


@app.get("/products")
def list_products(
    category: str | None = None,
    sort: Literal["sku", "price_cents", "-price_cents"] = "sku",
    limit: Annotated[int, Query(ge=1, le=50)] = 2,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> ProductPage:
    found = [p for p in products if category is None or p.category == category]
    found.sort(key=lambda p: p.sku)
    if sort != "sku":
        found.sort(key=lambda p: p.price_cents, reverse=sort.startswith("-"))
    return ProductPage(items=found[offset:offset + limit], total=len(found), limit=limit, offset=offset)
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn pagination:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/products
curl "http://127.0.0.1:8000/products?offset=2"
curl "http://127.0.0.1:8000/products?category=cables&sort=-price_cents&limit=3"
curl "http://127.0.0.1:8000/products?offset=100"
curl -i "http://127.0.0.1:8000/products?sort=name"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"items":[{"sku":"CBL-001","category":"cables","price_cents":1290},{"sku":"CBL-002","category":"cables","price_cents":2490}],"total":4,"limit":2,"offset":0}

200 application/json
{"items":[{"sku":"CBL-003","category":"cables","price_cents":1290},{"sku":"LMP-001","category":"lighting","price_cents":8990}],"total":4,"limit":2,"offset":2}

200 application/json
{"items":[{"sku":"CBL-002","category":"cables","price_cents":2490},{"sku":"CBL-001","category":"cables","price_cents":1290},{"sku":"CBL-003","category":"cables","price_cents":1290}],"total":3,"limit":3,"offset":0}

200 application/json
{"items":[],"total":4,"limit":2,"offset":100}

422 application/json
{"detail":[{"type":"literal_error","loc":["query","sort"],"msg":"Input should be 'sku', 'price_cents' or '-price_cents'","input":"name","ctx":{"expected":"'sku', 'price_cents' or '-price_cents'"}}]}
```

A segunda página continua de onde a primeira parou. Na ordenação por preço, os dois produtos de 1290 ficam na ordem do SKU. Um offset além do fim dá uma lista vazia com 200, porque a requisição é válida.

## Erros comuns

Contar depois de cortar: `total` vira o tamanho da página. Falta de ordem fixa: o mesmo item aparece em duas páginas e outro em nenhuma. Um offset muito grande em um banco: ele lê e descarta tudo que vem antes; para listas longas, um cursor baseado no último item é mais rápido.

## Segurança

Sempre defina um máximo para `limit`. Nunca passe o texto de ordenação direto para uma consulta ao banco: a lista fechada de opções é o que protege você.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m04/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Faça GET /products retornar `ProductPage`, com items, total, limit e offset. Aceite `sort` com as opções `sku` e `-quantity` e use o SKU para desempatar.

## Resumo

Filtre, ordene com critério de desempate, conte e só então corte a página.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Headers de resposta e Location](../response-headers/README.pt-BR.md) · [Próxima: Respostas vazias e condicionais](../conditional-responses/README.pt-BR.md)
