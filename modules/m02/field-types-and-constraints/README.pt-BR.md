# Tipos de campo e restrições

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Restringir campos com Field, tipos anotados e tipos padrão

## Pré-requisitos

[Modelos do Pydantic v2](../pydantic-basics/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

`Field` acrescenta regras a um campo: `min_length` e `max_length` para textos, `gt`, `ge`, `lt` e `le` para números e `pattern` para um formato.

Muitas regras já são tipos. `date` aceita só datas reais, `Decimal` guarda números decimais exatos, e `Literal` aceita só os valores listados.

Quando uma regra se repete, dê um nome a ela com `Annotated`. No exemplo, `Sku` é um tipo que carrega seu pattern e sua descrição, e qualquer modelo pode usá-lo.

## Exemplos

Um produto com um tipo nomeado, textos limitados, uma lista fechada e um peso exato:

O exemplo é o arquivo `inventory-service/steps/m02/examples/field_types_and_constraints.py`:

```python
from datetime import date
from decimal import Decimal
from typing import Annotated, Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Field types and constraints")

Sku = Annotated[str, Field(pattern=r"^[A-Z]{3}-[0-9]{3}$", description="Three letters, a hyphen and three digits.")]


class Product(BaseModel):
    sku: Sku
    name: str = Field(min_length=1, max_length=80)
    unit: Literal["piece", "box"] = "piece"
    price_cents: int = Field(gt=0)
    weight_kg: Decimal = Field(gt=0, max_digits=6, decimal_places=3)
    available_from: date


@app.post("/products")
def create_product(product: Product):
    return product
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/field-ok.json`:

```json
{
  "sku": "CBL-002",
  "name": "HDMI cable 2 m",
  "unit": "box",
  "price_cents": 2490,
  "weight_kg": "0.120",
  "available_from": "2026-02-01"
}
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/field-bad.json`:

```json
{
  "sku": "cable",
  "name": "",
  "unit": "bag",
  "price_cents": 0,
  "weight_kg": "0.12345",
  "available_from": "2026-02-30"
}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn field_types_and_constraints:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/field-ok.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/field-bad.json"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","unit":"box","price_cents":2490,"weight_kg":"0.120","available_from":"2026-02-01"}

422 application/json
{"detail":[{"type":"string_pattern_mismatch","loc":["body","sku"],"msg":"String should match pattern '^[A-Z]{3}-[0-9]{3}$'","input":"cable","ctx":{"pattern":"^[A-Z]{3}-[0-9]{3}$"}},{"type":"string_too_short","loc":["body","name"],"msg":"String should have at least 1 character","input":"","ctx":{"min_length":1}},{"type":"literal_error","loc":["body","unit"],"msg":"Input should be 'piece' or 'box'","input":"bag","ctx":{"expected":"'piece' or 'box'"}},{"type":"greater_than","loc":["body","price_cents"],"msg":"Input should be greater than 0","input":0,"ctx":{"gt":0}},{"type":"decimal_max_places","loc":["body","weight_kg"],"msg":"Decimal input should have no more than 3 decimal places","input":"0.12345","ctx":{"decimal_places":3}},{"type":"date_from_datetime_parsing","loc":["body","available_from"],"msg":"Input should be a valid date or datetime, day value is outside expected range","input":"2026-02-30","ctx":{"error":"day value is outside expected range"}}]}
```

O segundo corpo tem um problema em cada campo, e o Pydantic informou todos de uma vez, então o cliente pode corrigir tudo em uma tentativa. O peso voltou como texto para manter as três casas decimais.

## Erros comuns

Usar `float` para dinheiro ou medidas que precisam de dígitos exatos: use inteiros em centavos ou `Decimal`. Um `min_length=1` que deixa passar um nome só com espaços: o tamanho conta espaços, e a lição sobre validadores mostra como limpá-los. Colocar a regra só no front-end: outros clientes não passam por ele.

## Segurança

Dê um tamanho máximo aos textos. Sem ele, um cliente pode enviar megabytes em um campo que deveria guardar um nome.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m02/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Em `NewProduct`, aplique o pattern do SKU, limite o nome a 80 caracteres, exija preço acima de zero e quantidade maior ou igual a zero. Envie valores inválidos e leia cada mensagem.

## Resumo

Use primeiro tipos precisos, `Field` para limites e `Annotated` para dar nome a uma regra repetida.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Modelos do Pydantic v2](../pydantic-basics/README.pt-BR.md) · [Próxima: Modelos aninhados e coleções](../nested-models/README.pt-BR.md)
