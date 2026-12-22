# Parâmetros de query, valores padrão e opcionais

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Declarar parâmetros de query obrigatórios, opcionais e com valor padrão

## Pré-requisitos

[Parâmetros de path e conversão de tipos](../path-parameters/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Parâmetros de query vêm depois do ponto de interrogação na URL, como pares nome=valor unidos pelo e comercial. Em geral, eles filtram, ordenam ou limitam um resultado.

Um argumento da função que não está no path vira parâmetro de query. Sem valor padrão, ele é obrigatório. Com valor padrão, é opcional, e a função recebe o padrão quando o cliente não envia nada.

O tipo `bool | None` com o padrão None permite separar três casos: verdadeiro, falso e não informado. Para booleanos, o FastAPI aceita textos como true, yes, on e 1.

## Exemplos

Uma rota com um parâmetro obrigatório, um com valor padrão e um opcional:

O exemplo é o arquivo `inventory-service/steps/m01/examples/query_parameters.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="Query parameters")


@app.get("/products")
def list_products(category: str, limit: int = 10, in_stock: bool | None = None):
    return {"category": category, "limit": limit, "inStock": in_stock}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn query_parameters:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl "http://127.0.0.1:8000/products?category=cables"
curl "http://127.0.0.1:8000/products?category=cables&limit=5&in_stock=yes"
curl -i http://127.0.0.1:8000/products
curl -i "http://127.0.0.1:8000/products?category=cables&limit=five"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"category":"cables","limit":10,"inStock":null}

200 application/json
{"category":"cables","limit":5,"inStock":true}

422 application/json
{"detail":[{"type":"missing","loc":["query","category"],"msg":"Field required","input":null}]}

422 application/json
{"detail":[{"type":"int_parsing","loc":["query","limit"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"five"}]}
```

Na primeira resposta, `limit` tem o valor padrão e `inStock` é null, porque nada foi enviado. Na segunda, o texto yes virou true. Um parâmetro obrigatório ausente e um número inválido dão 422, com valores diferentes em `type`.

## Erros comuns

URL sem aspas no terminal: o shell interpreta o e comercial e corta o comando. Escrever `limit: int | None` sem valor padrão: o parâmetro aceita null, mas continua obrigatório. Tratar None como falso: verifique qual dos três casos você recebeu.

## Segurança

A URL inteira costuma ir parar em logs e no histórico do navegador. Não envie senhas, tokens ou dados pessoais na query.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m01/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Faça GET /products aceitar uma `category` opcional e um `limit` com o padrão 10. Filtre a lista por categoria só quando ela for informada e retorne no máximo `limit` itens.

## Resumo

Argumentos fora do path são parâmetros de query, e o valor padrão decide se eles são obrigatórios.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Parâmetros de path e conversão de tipos](../path-parameters/README.pt-BR.md) · [Próxima: Validando parâmetros com Path e Query](../parameter-validation/README.pt-BR.md)
