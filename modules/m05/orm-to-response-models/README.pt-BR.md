# De objetos ORM a modelos de resposta

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Converter objetos ORM em modelos de resposta do Pydantic com from_attributes

## Pré-requisitos

[Transações, constraints e erros de integridade](../transactions-and-integrity/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

O objeto do ORM descreve a tabela, e o modelo de resposta descreve o que o cliente pode ver. Eles se parecem, mas mudam por motivos diferentes, então mantenha-os separados.

Com `from_attributes=True`, um modelo do Pydantic lê atributos em vez de chaves de dicionário. A rota retorna o objeto do ORM, e o FastAPI o converte por meio do `response_model`. Fora de uma rota, use `model_validate`.

A conversão também segue os relacionamentos: a `category` do produto vira um `CategoryOut`. Como ela toca em `product.category`, carregue esse relacionamento na consulta.

## Exemplos

A tabela tem uma coluna privada, `supplier_cost_cents`, que nenhum modelo de resposta menciona:

O exemplo é o arquivo `inventory-service/steps/m05/examples/orm_to_response_models.py`:

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
from sqlalchemy import ForeignKey, select
from sqlalchemy.orm import Mapped, joinedload, mapped_column, relationship

from database import Base, SessionDep, practice_tables


class Category(Base):
    __tablename__ = "category"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str]
    supplier_cost_cents: Mapped[int]
    category_id: Mapped[int] = mapped_column(ForeignKey("category.id"))
    category: Mapped[Category] = relationship()


class FromOrm(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class CategoryOut(FromOrm):
    name: str


class ProductOut(FromOrm):
    sku: str
    name: str
    category: CategoryOut


app = FastAPI(title="ORM to response models", lifespan=practice_tables(lambda: [
    Product(sku="CBL-001", name="USB-C cable 1 m", supplier_cost_cents=430, category=Category(name="cables")),
    Product(sku="LMP-001", name="Desk lamp", supplier_cost_cents=3100, category=Category(name="lighting")),
]))


@app.get("/products", response_model=list[ProductOut])
def list_products(session: SessionDep):
    return session.scalars(select(Product).options(joinedload(Product.category)).order_by(Product.id)).all()


@app.get("/products/{sku}/label")
def read_label(sku: str, session: SessionDep):
    product = session.scalar(select(Product).where(Product.sku == sku))
    if product is None:
        raise HTTPException(404, "Product not found.")
    return ProductOut.model_validate(product).model_dump(include={"sku", "name"})
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn orm_to_response_models:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/products
curl http://127.0.0.1:8000/products/CBL-001/label
curl -i http://127.0.0.1:8000/products/ZZZ-999/label
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
[{"sku":"CBL-001","name":"USB-C cable 1 m","category":{"name":"cables"}},{"sku":"LMP-001","name":"Desk lamp","category":{"name":"lighting"}}]

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m"}

404 application/json
{"detail":"Product not found."}
```

O custo do fornecedor nunca saiu, porque a resposta contém só o que o modelo declara. A categoria chegou como um objeto dentro de cada produto.

## Erros comuns

Um erro dizendo que a entrada deveria ser um dicionário válido: falta `from_attributes`. Uma lista lenta: a conversão carregou cada relacionamento separadamente. Retornar o objeto do ORM sem modelo de resposta: o FastAPI pode enviar todas as colunas carregadas, inclusive as privadas.

## Segurança

O modelo de resposta é a lista do que tem permissão para sair. Uma nova coluna privada na tabela continua privada até alguém adicioná-la ao modelo de propósito.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m05/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Crie `schemas.py` com `NewProduct`, `ProductOut` e `ProductDetail`, que acrescenta os movimentos. Use-os como `response_model`, retorne objetos do ORM e remova os dicionários que você montava à mão.

## Resumo

Um modelo para a tabela e outro para a resposta, ligados por `from_attributes`.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Transações, constraints e erros de integridade](../transactions-and-integrity/README.pt-BR.md) · [Próxima: Migrations com Alembic](../alembic-migrations/README.pt-BR.md)
