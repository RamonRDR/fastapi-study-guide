# Modelos aninhados e coleções

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Modelar objetos aninhados, listas e dicionários em corpos de requisição

## Pré-requisitos

[Tipos de campo e restrições](../field-types-and-constraints/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Um campo pode ser outro modelo. O JSON passa a ter um objeto dentro de outro, e cada nível é validado por sua própria classe.

`list[OrderItem]` é uma lista em que cada elemento segue o modelo. `dict[str, str]` é um objeto de chaves livres, útil para etiquetas, mas documenta pouco: prefira um modelo quando você conhece os nomes.

A localização do erro segue o caminho até o problema. Listas aparecem com a posição, a partir do zero.

## Exemplos

Um pedido com endereço, lista de itens e etiquetas livres:

O exemplo é o arquivo `inventory-service/steps/m02/examples/nested_models.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Nested models")


class Address(BaseModel):
    city: str
    street: str


class OrderItem(BaseModel):
    sku: str
    quantity: int = Field(gt=0)


class Order(BaseModel):
    deliver_to: Address
    items: list[OrderItem] = Field(min_length=1)
    labels: dict[str, str] = {}


@app.post("/orders")
def create_order(order: Order):
    units = sum(item.quantity for item in order.items)
    return {"city": order.deliver_to.city, "units": units, "labels": order.labels}
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/order.json`:

```json
{
  "deliver_to": {
    "city": "Recife",
    "street": "Rua das Flores, 10"
  },
  "items": [
    {
      "sku": "CBL-001",
      "quantity": 2
    },
    {
      "sku": "LMP-001",
      "quantity": 1
    }
  ],
  "labels": {
    "channel": "store"
  }
}
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/order-bad.json`:

```json
{
  "deliver_to": {
    "city": "Recife"
  },
  "items": [
    {
      "sku": "CBL-001",
      "quantity": 2
    },
    {
      "sku": "LMP-001",
      "quantity": 0
    }
  ]
}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn nested_models:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -X POST http://127.0.0.1:8000/orders -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/order.json"
curl -i -X POST http://127.0.0.1:8000/orders -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/order-bad.json"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"city":"Recife","units":3,"labels":{"channel":"store"}}

422 application/json
{"detail":[{"type":"missing","loc":["body","deliver_to","street"],"msg":"Field required","input":{"city":"Recife"}},{"type":"greater_than","loc":["body","items",1,"quantity"],"msg":"Input should be greater than 0","input":0,"ctx":{"gt":0}}]}
```

No código, os itens são objetos, então `item.quantity` funciona. Na segunda resposta, um erro está na rua do endereço e o outro no item da posição 1, o segundo da lista.

## Erros comuns

Aceitar uma lista vazia sem perceber: use `min_length=1` na lista quando ela precisa de pelo menos um elemento. Procurar o primeiro item na posição 1: as posições começam em zero. Modelos com muitos níveis: ficam difíceis de usar e de mudar, então mantenha-os rasos.

## Segurança

Limite também o tamanho das listas, com `max_length`. Uma requisição com um milhão de itens custa memória e tempo.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m02/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Crie o modelo `Dimensions`, com `width_mm` e `height_mm`, ambos acima de zero, e adicione `dimensions: Dimensions | None = None` a `NewProduct`. Crie um produto com dimensões e outro sem.

## Resumo

Modelos podem conter modelos e listas de modelos, e `loc` mostra o caminho até o valor inválido.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tipos de campo e restrições](../field-types-and-constraints/README.pt-BR.md) · [Próxima: Validadores de campo e de modelo](../validators/README.pt-BR.md)
