# Modelos separados de entrada e saída

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Desenhar modelos de criação, atualização e leitura para que os clientes nunca recebam campos internos

## Pré-requisitos

[Validadores de campo e de modelo](../validators/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

O que o cliente pode enviar não é o mesmo que ele pode ler. Ao criar, ainda não há id; ao ler, o id aparece e o custo do fornecedor não pode aparecer.

Por isso cada operação ganha seu modelo: `ProductCreate`, `ProductUpdate` e `ProductRead`. Uma classe base guarda os campos comuns, então as regras são escritas uma vez só.

`extra="forbid"` faz a entrada recusar campos desconhecidos. Sem isso, o Pydantic os ignora em silêncio, e o cliente acha que foram aceitos.

## Exemplos

A linha guardada tem um custo que nenhum modelo de saída declara:

O exemplo é o arquivo `inventory-service/steps/m02/examples/input_output_models.py`:

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="Input and output models")


class ProductBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    price_cents: int = Field(gt=0)


class ProductCreate(ProductBase):
    sku: str


class ProductUpdate(ProductBase):
    pass


class ProductRead(BaseModel):
    id: int
    sku: str
    name: str
    price_cents: int


rows = {}


@app.post("/products", status_code=201)
def create_product(product: ProductCreate) -> ProductRead:
    row = {"id": len(rows) + 1, "supplier_cost_cents": 700, **product.model_dump()}
    rows[row["id"]] = row
    return ProductRead(**row)


@app.put("/products/{product_id}")
def replace_product(product_id: int, product: ProductUpdate) -> ProductRead:
    if product_id not in rows:
        raise HTTPException(404, "Product not found.")
    rows[product_id].update(product.model_dump())
    return ProductRead(**rows[product_id])
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/create.json`:

```json
{
  "sku": "CBL-002",
  "name": "HDMI cable 2 m",
  "price_cents": 2490
}
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/create-extra.json`:

```json
{
  "sku": "CBL-003",
  "name": "HDMI cable 3 m",
  "price_cents": 2990,
  "id": 99
}
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/replace.json`:

```json
{
  "name": "HDMI cable 2 m, black",
  "price_cents": 2590
}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn input_output_models:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/create.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/create-extra.json"
curl -X PUT http://127.0.0.1:8000/products/1 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/replace.json"
curl -i -X PUT http://127.0.0.1:8000/products/9 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/replace.json"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
201 application/json
{"id":1,"sku":"CBL-002","name":"HDMI cable 2 m","price_cents":2490}

422 application/json
{"detail":[{"type":"extra_forbidden","loc":["body","id"],"msg":"Extra inputs are not permitted","input":99}]}

200 application/json
{"id":1,"sku":"CBL-002","name":"HDMI cable 2 m, black","price_cents":2590}

404 application/json
{"detail":"Product not found."}
```

O cliente recebeu um id que não escolheu, e o custo nunca apareceu. A tentativa de escolher o id foi recusada com `extra_forbidden`. O PUT manteve o id e o SKU, porque `ProductUpdate` não os tem. O PUT em um produto que não existe recebeu 404.

## Erros comuns

Um modelo para tudo, com muitos campos opcionais: ninguém sabe o que é obrigatório em cada operação. O modelo de leitura herdar do modelo de criação: regras de entrada chegam à saída, e dados antigos que quebram uma regra nova deixam de ser lidos. Copiar o corpo inteiro para a linha guardada sem um modelo de entrada: o cliente poderia preencher campos internos.

## Segurança

Deixar o cliente preencher campos como id, dono ou custo é uma falha conhecida, chamada de mass assignment. Um modelo de entrada separado, que lista o que é aceito, evita isso.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m02/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Separe `NewProduct` em `ProductCreate` e `ProductRead`. O modelo de leitura não pode ter `supplier_cost_cents`. Faça o modelo de criação recusar campos extras e retorne `ProductRead` em POST /products.

## Resumo

Um modelo por intenção: o que entra, o que muda e o que sai.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Validadores de campo e de modelo](../validators/README.pt-BR.md) · [Próxima: Filtrando a saída com response_model](../response-model/README.pt-BR.md)
