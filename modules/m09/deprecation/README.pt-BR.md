# Depreciação e sunset

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Marcar operações como depreciadas e comunicar um prazo de remoção

## Pré-requisitos

[Estratégias de versionamento de API](../versioning-strategies/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Deprecated significa: ainda funciona, mas não use em código novo. A remoção vem depois, em uma data anunciada.

Há sinais para pessoas e para programas. `deprecated=True` marca a operação no documento, e o `/docs` a mostra riscada. O header `Deprecation` dá a data a partir da qual ela está obsoleta, `Sunset` a data depois da qual ela pode parar, e `Link` com `successor-version` o endereço novo.

Um bom plano tem passos: publicar a versão nova, anunciar as datas, medir quem ainda usa a antiga, conversar com esses clientes, remover. Depois da remoção, o 410 explica que o endereço existiu e acabou.

## Exemplos

A versão 1 está obsoleta, a versão 2 é a sucessora e a versão 0 já foi removida. As datas são fictícias:

O exemplo é o arquivo `inventory-service/steps/m09/examples/deprecation.py`:

```python
from datetime import datetime, timezone
from email.utils import format_datetime

from fastapi import APIRouter, Depends, FastAPI, HTTPException, Response

app = FastAPI(title="Deprecation")
DEPRECATED = datetime(2030, 1, 31, tzinfo=timezone.utc)
SUNSET = datetime(2030, 7, 31, tzinfo=timezone.utc)


def announce(response: Response):
    response.headers["Deprecation"] = f"@{int(DEPRECATED.timestamp())}"
    response.headers["Sunset"] = format_datetime(SUNSET, usegmt=True)
    response.headers["Link"] = '</v2/product>; rel="successor-version"'


v1 = APIRouter(prefix="/v1", deprecated=True, dependencies=[Depends(announce)])


@v1.get("/product")
def old_product():
    return {"sku": "CBL-001", "price": 12.9}


@app.get("/v2/product")
def new_product():
    return {"sku": "CBL-001", "price_cents": 1290}


@app.get("/v0/product", include_in_schema=False)
def removed_product():
    raise HTTPException(410, "Version 0 was removed. Use /v2/product.")


@app.get("/deprecated-operations", include_in_schema=False)
def deprecated_operations():
    return [path for path, methods in app.openapi()["paths"].items() if methods["get"].get("deprecated")]


app.include_router(v1)
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn deprecation:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i http://127.0.0.1:8000/v1/product
curl http://127.0.0.1:8000/v2/product
curl -i http://127.0.0.1:8000/v0/product
curl http://127.0.0.1:8000/deprecated-operations
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
deprecation: @1896048000
sunset: Wed, 31 Jul 2030 00:00:00 GMT
link: </v2/product>; rel="successor-version"
{"sku":"CBL-001","price":12.9}

200 application/json
{"sku":"CBL-001","price_cents":1290}

410 application/json
{"detail":"Version 0 was removed. Use /v2/product."}

200 application/json
["/v1/product"]
```

A versão 1 respondeu normalmente e anunciou o seu fim em três headers. `Deprecation` usa os segundos desde 1970 depois de um `@`, e `Sunset` usa o formato de data do HTTP. A versão 0 respondeu 410, e o documento marca só a versão 1.

## Erros comuns

Marcar como obsoleta sem oferecer substituta: o cliente não tem para onde ir. Anunciar sem medir: registre o uso por cliente antes de remover. `Sunset` antes de `Deprecation`: as datas precisam estar em ordem.

## Segurança

Até a remoção, a versão antiga continua recebendo correções de segurança. Desligue-a por alguns minutos antes da data final, com aviso: isso encontra clientes esquecidos enquanto ainda há tempo.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m09/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Marque a sua versão 1 com `deprecated=True` no router e adicione os três headers com uma dependência. Confirme com `curl -i` que a versão 2 não os tem.

## Resumo

Anuncie com datas e uma sucessora, meça o uso e só então remova.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Estratégias de versionamento de API](../versioning-strategies/README.pt-BR.md) · [Próxima: GraphQL e WebSockets em resumo](../graphql-and-websockets/README.pt-BR.md)
