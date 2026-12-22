# Serialização, aliases e modo JSON

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Controlar a serialização com aliases, model_dump e o modo JSON

## Pré-requisitos

[Lendo erros de validação (422)](../validation-errors/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Serializar é transformar o objeto em algo que pode viajar. `model_dump()` mantém tipos do Python, como `Decimal` e `date`; `model_dump(mode="json")` retorna só o que existe em JSON.

Um alias é o nome público de um campo. Com `alias_generator=to_camel`, o código usa `weight_kg` e o JSON usa `weightKg`. `populate_by_name=True` permite que o seu próprio código crie o objeto com o nome Python.

O FastAPI responde com os aliases por padrão. Quando você mesmo chama `model_dump`, os aliases só aparecem com `by_alias=True`.

## Exemplos

O mesmo objeto como resposta, como dicionários e como entrada:

O exemplo é o arquivo `inventory-service/steps/m02/examples/serialization.py`:

```python
from datetime import date
from decimal import Decimal

from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

app = FastAPI(title="Serialization")


class Product(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    sku: str
    weight_kg: Decimal
    available_from: date


product = Product(sku="CBL-001", weight_kg=Decimal("0.050"), available_from=date(2026, 1, 15))


@app.get("/product")
def read_product() -> Product:
    return product


@app.get("/dumps")
def show_dumps():
    return {
        "python": str(product.model_dump()),
        "json": product.model_dump(mode="json"),
        "byAlias": product.model_dump(mode="json", by_alias=True, exclude={"sku"}),
    }


@app.post("/product")
def receive_product(received: Product) -> Product:
    return received
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/camel.json`:

```json
{
  "sku": "CBL-002",
  "weightKg": "0.120",
  "availableFrom": "2026-02-01"
}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn serialization:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/product
curl http://127.0.0.1:8000/dumps
curl -X POST http://127.0.0.1:8000/product -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/camel.json"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"sku":"CBL-001","weightKg":"0.050","availableFrom":"2026-01-15"}

200 application/json
{"python":"{'sku': 'CBL-001', 'weight_kg': Decimal('0.050'), 'available_from': datetime.date(2026, 1, 15)}","json":{"sku":"CBL-001","weight_kg":"0.050","available_from":"2026-01-15"},"byAlias":{"weightKg":"0.050","availableFrom":"2026-01-15"}}

200 application/json
{"sku":"CBL-002","weightKg":"0.120","availableFrom":"2026-02-01"}
```

No texto `python` aparecem `Decimal` e `datetime.date`; no `json`, só textos. A entrada chegou com os nomes públicos e a resposta os manteve.

## Erros comuns

Passar um `model_dump()` com datas para `json.dumps`: falha, então use o modo JSON. Misturar dois estilos de nomes na mesma API: escolha um e aplique-o com uma classe base. Mudar um alias em uma API publicada: para o cliente, o campo desapareceu.

## Segurança

`exclude` no dump é útil, mas fácil de esquecer em uma das chamadas. Para campos que nunca podem sair, use um modelo de saída sem eles.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m02/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Crie `ApiModel`, com `alias_generator=to_camel`, `populate_by_name=True` e `extra="forbid"`, e faça seus modelos herdarem dele. Em `ProductRead`, use `extra="ignore"`, porque as linhas guardadas têm campos internos. Confira se as respostas agora usam `priceCents`.

## Resumo

Nomes Python por dentro, nomes públicos por fora: os aliases traduzem, e o modo JSON torna os valores transportáveis.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Lendo erros de validação (422)](../validation-errors/README.pt-BR.md) · [Próxima: Atualizações parciais com PATCH](../partial-updates/README.pt-BR.md)
