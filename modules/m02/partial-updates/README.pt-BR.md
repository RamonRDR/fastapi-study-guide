# Atualizações parciais com PATCH

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar atualizações parciais com exclude_unset sem sobrescrever campos ausentes

## Pré-requisitos

[Serialização, aliases e modo JSON](../serialization/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Em um PATCH, um campo ausente significa não mexa nele, e um campo com null significa apague. O modelo precisa distinguir os dois.

O Pydantic lembra quais campos o cliente enviou. `model_dump(exclude_unset=True)` retorna só esses, mesmo que um valor enviado seja igual ao padrão.

No modelo de PATCH todo campo tem um padrão, então nenhum é obrigatório. Esses padrões nunca são usados: o `exclude_unset` os deixa de fora. Um campo que não pode ser null, como o preço, mantém o tipo sem None, então um null explícito recebe 422.

## Exemplos

O produto primeiro muda de preço e depois apaga sua nota:

O exemplo é o arquivo `inventory-service/steps/m02/examples/partial_updates.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Partial updates")


class Product(BaseModel):
    name: str
    price_cents: int = Field(gt=0)
    note: str | None = None


class ProductPatch(BaseModel):
    name: str = "unused"
    price_cents: int = Field(default=1, gt=0)
    note: str | None = None


stored = {"value": Product(name="USB-C cable 1 m", price_cents=1290, note="Blue box")}


@app.get("/product")
def read_product() -> Product:
    return stored["value"]


@app.patch("/product")
def update_product(patch: ProductPatch) -> Product:
    changes = patch.model_dump(exclude_unset=True)
    stored["value"] = stored["value"].model_copy(update=changes)
    return stored["value"]
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/patch-price.json`:

```json
{
  "price_cents": 1190
}
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/patch-note.json`:

```json
{
  "note": null
}
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/practice-create.json`:

```json
{
  "sku": "CBL-002",
  "name": "  HDMI   cable 2 m ",
  "category": "cables",
  "priceCents": 2490,
  "quantity": 40,
  "dimensions": {
    "widthMm": 90,
    "heightMm": 180
  }
}
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/practice-patch.json`:

```json
{
  "priceCents": 1190
}
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/empty.json`:

```json
{}
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/blank-name.json`:

```json
{
  "name": "   "
}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn partial_updates:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -X PATCH http://127.0.0.1:8000/product -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/patch-price.json"
curl -X PATCH http://127.0.0.1:8000/product -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/patch-note.json"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"name":"USB-C cable 1 m","price_cents":1190,"note":"Blue box"}

200 application/json
{"name":"USB-C cable 1 m","price_cents":1190,"note":null}
```

O primeiro PATCH mudou só o preço e manteve a nota. O segundo enviou null para a nota, e só ela foi apagada.

## Erros comuns

Usar `model_dump()` sem `exclude_unset`: todo campo não enviado volta ao padrão. Usar `exclude_none` no lugar: o cliente não consegue mais apagar nada. Confiar que `model_copy(update=...)` valida: ele não valida, então o modelo de PATCH precisa carregar as regras.

## Segurança

Dois clientes mudando o mesmo produto ao mesmo tempo podem desfazer o trabalho um do outro. O módulo sobre erros e respostas mostra o ETag, uma forma de perceber isso.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m02/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Crie `ProductPatch`, com nome, preço e quantidade, e adicione PATCH /products/{sku}. Com um `model_validator`, recuse um corpo vazio conferindo `model_fields_set`. Aplique aqui também a regra do nome: coloque a limpeza em uma função e chame-a nos validadores dos dois modelos, para que um PATCH não guarde o que um POST recusa. Os arquivos practice-create, practice-patch, empty e blank-name, na pasta requests, servem de teste.

Para comparar com a referência, pare o seu servidor e execute a solução:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/solution --host 127.0.0.1 --port 8000
```

Envie estas requisições:

```bash
curl http://127.0.0.1:8000/products
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/practice-create.json"
curl -X PATCH http://127.0.0.1:8000/products/CBL-001 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/practice-patch.json"
curl -i -X PATCH http://127.0.0.1:8000/products/CBL-001 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/empty.json"
curl -i -X PATCH http://127.0.0.1:8000/products/CBL-001 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/blank-name.json"
```

As respostas, na ordem:

```text
200 application/json
[{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":120,"dimensions":null}]

201 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","category":"cables","priceCents":2490,"quantity":40,"dimensions":{"widthMm":90,"heightMm":180}}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1190,"quantity":120,"dimensions":null}

422 application/json
{"detail":[{"type":"value_error","loc":["body"],"msg":"Value error, send at least one field","input":{},"ctx":{"error":{}}}]}

422 application/json
{"detail":[{"type":"value_error","loc":["body","name"],"msg":"Value error, the name must not be blank","input":"   ","ctx":{"error":{}}}]}
```

## Resumo

O modelo de PATCH não tem campos obrigatórios, e `exclude_unset=True` aplica só o que o cliente enviou.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Serialização, aliases e modo JSON](../serialization/README.pt-BR.md)
