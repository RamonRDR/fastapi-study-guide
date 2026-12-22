# Dependências de classe e dependências com yield

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever dependências de classe e dependências com yield que liberam recursos

## Pré-requisitos

[Injeção de dependências com Depends](../dependency-injection/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma classe também serve de dependência: o FastAPI a chama para criar o objeto, e os argumentos do `__init__` viram parâmetros da requisição. Você recebe atributos, que o editor completa, em vez de chaves de dicionário.

Com `Annotated[ProductFilter, Depends()]`, o tipo e a dependência são a mesma coisa, então não é preciso repetir o nome.

Uma função com `yield` tem duas metades. O que vem antes é executado antes da rota; o valor vai para a rota; o que vem depois libera o recurso. Com `try` e `finally`, a liberação acontece mesmo que a rota falhe.

## Exemplos

Uma classe de filtro e um recurso que abre e fecha, com uma lista que registra a ordem dos eventos:

O exemplo é o arquivo `inventory-service/steps/m03/examples/class_and_yield_dependencies.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI

app = FastAPI(title="Class and yield dependencies")
events = []


class ProductFilter:
    def __init__(self, category: str | None = None, in_stock: bool = False):
        self.category = category
        self.in_stock = in_stock


# With async, the closing runs right after the response is sent, before the next request.
async def stock_file():
    events.append("open")
    try:
        yield {"CBL-001": 120}
    finally:
        events.append("close")


@app.get("/products")
def list_products(filters: Annotated[ProductFilter, Depends()]):
    return {"category": filters.category, "inStock": filters.in_stock}


@app.get("/stock/{sku}")
def read_stock(sku: str, stock: Annotated[dict, Depends(stock_file)]):
    events.append("read " + sku)
    return {"sku": sku, "quantity": stock[sku]}


@app.get("/events")
def read_events():
    return events
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn class_and_yield_dependencies:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl "http://127.0.0.1:8000/products?category=cables&in_stock=true"
curl http://127.0.0.1:8000/stock/CBL-001
curl -i http://127.0.0.1:8000/stock/ZZZ-999
curl http://127.0.0.1:8000/events
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"category":"cables","inStock":true}

200 application/json
{"sku":"CBL-001","quantity":120}

500 text/plain
Internal Server Error

200 application/json
["open","read CBL-001","close","open","read ZZZ-999","close"]
```

A lista de eventos mostra open, read e close para a requisição que funcionou e também para a que falhou com 500. É essa a garantia que você quer para arquivos e sessões de banco.

## Erros comuns

Deixar de fora o `finally`: quando a rota falha, a limpeza é pulada. Usar `yield` duas vezes: uma dependência entrega só um valor. Engolir a exceção em um `except` sem lançá-la de novo: a falha some do log.

## Segurança

Um recurso que não é liberado só vira problema sob carga, quando as conexões acabam. Sempre abra e feche na mesma dependência.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m03/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Transforme `page_options` em uma classe `Page`, com os atributos `limit` e `offset`, e use `Annotated[Page, Depends()]` na rota.

## Resumo

Classes agrupam parâmetros; `yield` com `finally` abre antes e sempre fecha depois.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Injeção de dependências com Depends](../dependency-injection/README.pt-BR.md) · [Próxima: Subdependências, cache e aliases com Annotated](../sub-dependencies/README.pt-BR.md)
