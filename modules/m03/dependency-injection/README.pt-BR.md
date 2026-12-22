# Injeção de dependências com Depends

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Declarar dependências com Depends e explicar como o FastAPI as resolve em cada requisição

## Pré-requisitos

[Atualizações parciais com PATCH](../../m02/partial-updates/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma dependência é uma função que prepara algo de que a rota precisa: opções, uma conexão, o usuário atual. A rota a declara com `Depends`, e o FastAPI a chama.

Em cada requisição, o FastAPI olha os argumentos da dependência como se fossem da rota, lê e valida os valores, chama a função e entrega o resultado. Depois executa a rota.

O ganho é que a regra fica em um lugar só. A rota diz do que precisa, não como construir, e nos testes você pode trocar a dependência por outra.

## Exemplos

Duas rotas compartilham as mesmas opções de paginação:

O exemplo é o arquivo `inventory-service/steps/m03/examples/dependency_injection.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, Query

app = FastAPI(title="Dependency injection")


def page_options(limit: Annotated[int, Query(ge=1, le=50)] = 10, offset: Annotated[int, Query(ge=0)] = 0):
    return {"limit": limit, "offset": offset}


@app.get("/products")
def list_products(page: Annotated[dict, Depends(page_options)]):
    return {"resource": "products", "page": page}


@app.get("/orders")
def list_orders(page: Annotated[dict, Depends(page_options)]):
    return {"resource": "orders", "page": page}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn dependency_injection:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/products
curl "http://127.0.0.1:8000/orders?limit=5&offset=20"
curl -i "http://127.0.0.1:8000/orders?limit=0"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"resource":"products","page":{"limit":10,"offset":0}}

200 application/json
{"resource":"orders","page":{"limit":5,"offset":20}}

422 application/json
{"detail":[{"type":"greater_than_equal","loc":["query","limit"],"msg":"Input should be greater than or equal to 1","input":"0","ctx":{"ge":1}}]}
```

Os limites valem para as duas rotas, e o erro aponta `limit` na query, como se o parâmetro fosse da própria rota. Em /docs, as duas operações mostram os dois parâmetros.

## Erros comuns

Escrever `Depends(page_options())`, com parênteses: isso chama a função quando o arquivo é carregado, então passe só o nome. Chamar a dependência à mão dentro da rota: a validação se perde. Usar `Depends` para um cálculo simples que não depende da requisição: uma função comum basta.

## Segurança

Conferências de acesso são boas dependências, porque uma regra compartilhada é difícil de esquecer pela metade. Mas uma dependência protege só as rotas que a declaram.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m03/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Confira se a aplicação responde:

```bash
curl http://127.0.0.1:8000/health
```

Mova `limit` e `offset` de GET /products para uma função `page_options` e receba o resultado com `Depends`. O comportamento precisa continuar igual, inclusive o 422 para `limit=0`.

## Resumo

Declare com `Depends` o que a rota precisa, e o FastAPI resolve a cada requisição, com validação e documentação.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Dependências de classe e dependências com yield](../class-and-yield-dependencies/README.pt-BR.md)
