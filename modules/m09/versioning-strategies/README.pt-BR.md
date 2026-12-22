# Estratégias de versionamento de API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar versionamento por path, por header e por media type e escolher um para o serviço

## Pré-requisitos

[Revisando uma mudança de contrato](../contract-review/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma versão nova só é necessária para uma mudança incompatível. Mudanças compatíveis entram na versão atual. Cada versão mantida tem um custo: testes, documentação e correções.

No caminho, `/v2/product` é fácil de ver, de testar e de registrar no log. Em um header, o endereço continua o mesmo, mas a versão fica escondida. No media type, com `Accept`, é o formato de cada resposta que tem versão; é o mais preciso e o mais difícil de usar.

Para a maioria dos serviços, use o caminho, só com a versão principal. Seja qual for a escolha, mantenha uma única regra e um único dado, e mude só os modelos de entrada e saída.

## Exemplos

O mesmo produto nas três estratégias:

O exemplo é o arquivo `inventory-service/steps/m09/examples/versioning.py`:

```python
from typing import Annotated, Literal

from fastapi import APIRouter, FastAPI, Header, HTTPException, Response
from pydantic import BaseModel

app = FastAPI(title="Versioning")
MEDIA_TYPES = {"application/vnd.inventory.v1+json": 1, "application/vnd.inventory.v2+json": 2}


class ProductV1(BaseModel):
    sku: str
    price: float


class ProductV2(BaseModel):
    sku: str
    price_cents: int


# One rule and one piece of data; only the format of the answer has versions.
def product(version: int) -> ProductV1 | ProductV2:
    data = {"sku": "CBL-001", "price_cents": 1290}
    return ProductV2(**data) if version == 2 else ProductV1(sku=data["sku"], price=data["price_cents"] / 100)


v1, v2 = APIRouter(prefix="/v1"), APIRouter(prefix="/v2")


@v1.get("/product")
def by_path_v1() -> ProductV1:
    return product(1)


@v2.get("/product")
def by_path_v2() -> ProductV2:
    return product(2)


app.include_router(v1)
app.include_router(v2)


@app.get("/by-header")
def by_header(response: Response, x_api_version: Annotated[Literal["1", "2"], Header()] = "1") -> ProductV1 | ProductV2:
    response.headers["Vary"] = "X-API-Version"
    return product(int(x_api_version))


def quality(accept: str, media_type: str) -> float:
    """Return the q of the most specific range of Accept that includes the media type."""
    found, q = 0, 0.0
    for item in accept.lower().split(","):
        name, *parameters = (part.strip() for part in item.split(";"))
        level = {"*/*": 1, "application/*": 2, media_type: 3}.get(name, 0)
        if level > found:
            weights = [p[2:] for p in parameters if p.startswith("q=")]
            try:
                found, q = level, float(weights[0]) if weights else 1.0
            except ValueError:
                continue  # A range with an invalid weight is ignored.
    return q


@app.get("/by-media-type")
def by_media_type(accept: Annotated[str, Header()] = "*/*"):
    # On a tie, max keeps the first one: version 1, so old clients do not break.
    wanted = max(MEDIA_TYPES, key=lambda media_type: quality(accept, media_type))
    if quality(accept, wanted) <= 0:
        raise HTTPException(406, {"supported": list(MEDIA_TYPES)})
    body = product(MEDIA_TYPES[wanted]).model_dump_json()
    return Response(body, media_type=wanted, headers={"Vary": "Accept"})
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn versioning:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/v1/product
curl http://127.0.0.1:8000/v2/product
curl -i http://127.0.0.1:8000/by-header -H "X-API-Version: 2"
curl http://127.0.0.1:8000/by-header
curl -i http://127.0.0.1:8000/by-media-type -H "Accept: application/vnd.inventory.v2+json"
curl http://127.0.0.1:8000/by-media-type -H "Accept: application/vnd.inventory.v1+json;q=0.5, application/vnd.inventory.v2+json"
curl http://127.0.0.1:8000/by-media-type -H "Accept: application/*"
curl http://127.0.0.1:8000/by-media-type -H "Accept: */*, application/vnd.inventory.v1+json;q=0"
curl -i http://127.0.0.1:8000/by-media-type -H "Accept: application/vnd.inventory.v3+json"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"sku":"CBL-001","price":12.9}

200 application/json
{"sku":"CBL-001","price_cents":1290}

200 application/json
vary: X-API-Version
{"sku":"CBL-001","price_cents":1290}

200 application/json
{"sku":"CBL-001","price":12.9}

200 application/vnd.inventory.v2+json
vary: Accept
{"sku":"CBL-001","price_cents":1290}

200 application/vnd.inventory.v2+json
{"sku":"CBL-001","price_cents":1290}

200 application/vnd.inventory.v1+json
{"sku":"CBL-001","price":12.9}

200 application/vnd.inventory.v2+json
{"sku":"CBL-001","price_cents":1290}

406 application/json
{"detail":{"supported":["application/vnd.inventory.v1+json","application/vnd.inventory.v2+json"]}}
```

A versão 1 dá o preço em float e a versão 2, em centavos. No header, sem um valor, a resposta foi a versão 1, então clientes antigos não quebraram. `Vary` diz aos caches que a resposta depende daquele header. Com dois media types no `Accept`, o peso `q` decidiu; com `application/*`, os dois empataram e a versão 1 respondeu. Um media type desconhecido recebeu 406 com a lista dos aceitos.

## Erros comuns

Copiar a aplicação inteira para a versão nova: as correções chegam só a uma das cópias. Usar a versão mais nova como padrão: um cliente que não escolhe quebra no dia da mudança. Uma versão nova para cada mudança pequena: ninguém acompanha.

## Segurança

A versão antiga precisa das mesmas proteções da nova. Atacantes procuram endereços antigos com regras antigas.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m09/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Deixe os endereços atuais como versão 1 e crie um router com o prefixo `/v2`, cujo modelo tem `price_cents`. Os dois devem usar o mesmo dicionário de produtos.

## Resumo

Crie versão só para o que quebra, prefira o caminho e mantenha uma regra para todas as versões.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Revisando uma mudança de contrato](../contract-review/README.pt-BR.md) · [Próxima: Depreciação e sunset](../deprecation/README.pt-BR.md)
