# Respostas vazias e condicionais

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Retornar respostas 204 e tratar requisições condicionais baseadas em ETag com 304

## Pré-requisitos

[Paginação, filtros e ordenação](../pagination/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Algumas respostas não têm corpo. O 204 diz que funcionou e não há nada para mostrar. O 304 diz que a cópia que o cliente já tem continua válida.

Um ETag é uma etiqueta da versão atual de um recurso. O cliente a guarda e a envia de volta em `If-None-Match`; se a etiqueta for a mesma, o servidor responde 304 e economiza a transferência.

A mesma etiqueta protege a escrita. Com `If-Match`, o cliente diz qual versão leu; se o recurso mudou desde então, o servidor responde 412, e ninguém sobrescreve o trabalho de outra pessoa sem perceber.

## Exemplos

O header com a etiqueta está em um arquivo, porque contém aspas e cada terminal as trata de um jeito. Assim funciona em todos os sistemas:

O exemplo é o arquivo `inventory-service/steps/m04/examples/conditional_responses.py`:

```python
from threading import Lock
from typing import Annotated

from fastapi import FastAPI, Header, HTTPException, Response, status

app = FastAPI(title="Conditional responses")
product = {"name": "USB-C cable 1 m", "version": 1}
lock = Lock()


def current_etag() -> str:
    return f'"v{product["version"]}"'


@app.get("/product")
def read_product(response: Response, if_none_match: Annotated[str | None, Header()] = None):
    with lock:
        name, etag = product["name"], current_etag()
    if if_none_match == etag:
        return Response(status_code=status.HTTP_304_NOT_MODIFIED, headers={"ETag": etag})
    response.headers["ETag"] = etag
    return {"name": name}


@app.put("/product", status_code=status.HTTP_204_NO_CONTENT)
def rename_product(name: str, if_match: Annotated[str, Header()]):
    # Compare and change in one step: another request must not run between the two.
    with lock:
        if if_match != current_etag():
            raise HTTPException(status.HTTP_412_PRECONDITION_FAILED, "The product changed. Read it again.")
        product.update(name=name, version=product["version"] + 1)
        etag = current_etag()
    return Response(status_code=status.HTTP_204_NO_CONTENT, headers={"ETag": etag})
```

Esta requisição usa o arquivo `inventory-service/steps/m04/requests/if-none-match.txt`:

```text
If-None-Match: "v1"
```

Esta requisição usa o arquivo `inventory-service/steps/m04/requests/if-match.txt`:

```text
If-Match: "v1"
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn conditional_responses:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i http://127.0.0.1:8000/product
curl -i http://127.0.0.1:8000/product -H "@inventory-service/steps/m04/requests/if-none-match.txt"
curl -i -X PUT "http://127.0.0.1:8000/product?name=USB-C%20cable" -H "@inventory-service/steps/m04/requests/if-match.txt"
curl -i -X PUT "http://127.0.0.1:8000/product?name=Old%20cable" -H "@inventory-service/steps/m04/requests/if-match.txt"
curl -i http://127.0.0.1:8000/product -H "@inventory-service/steps/m04/requests/if-none-match.txt"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
etag: "v1"
{"name":"USB-C cable 1 m"}

304
etag: "v1"

204
etag: "v2"

412 application/json
{"detail":"The product changed. Read it again."}

200 application/json
etag: "v2"
{"name":"USB-C cable"}
```

A primeira resposta trouxe a etiqueta `"v1"`, e a segunda confirmou a cópia com 304. O PUT com v1 funcionou e criou a v2. O segundo PUT ainda usava v1, então recebeu 412. Na última requisição a cópia antiga já não valia, e veio a resposta completa.

## Erros comuns

Um ETag sem as aspas duplas: elas fazem parte do valor. Enviar corpo com 304 ou 204: esses status não permitem. Deixar `If-Match` opcional quando sobrescrever é um risco real: os clientes esquecem de enviá-lo. Comparar e mudar em passos separados: duas requisições ao mesmo tempo poderiam passar, por isso o exemplo usa um lock. Com um banco de dados, um único UPDATE condicional faz esse trabalho.

## Segurança

A etiqueta não deve revelar dados internos. Um hash do conteúdo público ou um número de versão basta.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m04/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Em GET /products/{sku}, calcule a etiqueta com um hash de `product.model_dump_json()`, envie-a em `ETag` e responda 304 quando `If-None-Match` for igual. Teste com curl: copie a etiqueta recebida para um arquivo de texto, no mesmo formato do exemplo.

Para comparar com a referência, pare o seu servidor e execute a solução:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/solution --host 127.0.0.1 --port 8000
```

Envie estas requisições:

```bash
curl "http://127.0.0.1:8000/products?sort=-quantity&limit=2"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m04/requests/new-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m04/requests/new-product.json"
curl -i http://127.0.0.1:8000/products/ZZZ-999
curl -i http://127.0.0.1:8000/products/LMP-001
curl http://127.0.0.1:8000/products/LMP-001/label
```

As respostas, na ordem:

```text
200 application/json
{"items":[{"sku":"CBL-001","name":"USB-C cable 1 m","quantity":120},{"sku":"LMP-001","name":"Desk lamp","quantity":15}],"total":3,"limit":2,"offset":0}

201 application/json
location: /products/CBL-002
{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":40}

409 application/problem+json
{"type":"about:blank","title":"Conflict","status":409,"detail":"The SKU CBL-002 already exists."}

404 application/problem+json
{"type":"about:blank","title":"Not Found","status":404,"detail":"No product has the SKU ZZZ-999."}

200 application/json
etag: "8128efdd129f5d2e"
{"sku":"LMP-001","name":"Desk lamp","quantity":15}

200 text/plain
LMP-001 | Desk lamp
```

## Resumo

O ETag identifica a versão: `If-None-Match` economiza transferências com 304, e `If-Match` evita atualizações perdidas com 412.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Paginação, filtros e ordenação](../pagination/README.pt-BR.md)
