# Evoluindo dados com segurança

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Planejar migrations aditivas e preenchimentos de dados que não quebram clientes em uso

## Pré-requisitos

[Migrations com Alembic](../alembic-migrations/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Enquanto uma versão nova é publicada, servidores antigos e novos usam o mesmo banco por algum tempo, e os clientes demoram ainda mais para mudar. Uma migration que remove ou renomeia uma coluna os quebra na hora.

O caminho seguro tem três passos. Expandir: adicionar a coluna nova, opcional ou com valor padrão. Preencher: copiar os dados antigos e fazer o serviço gravar as duas. Contrair: remover a coluna antiga só quando ninguém mais a lê.

No exemplo, `price`, um número decimal em ponto flutuante, dá lugar a `price_cents`, um inteiro. A API segue o mesmo caminho e responde com os dois campos por um tempo.

## Exemplos

O serviço no meio da mudança, a migration que expande e preenche e a que contrai:

O exemplo é o arquivo `inventory-service/steps/m05/examples/data_evolution.py`:

```python
import os
from typing import Annotated

from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

engine = create_engine(os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///migrations.db"))
app = FastAPI(title="Data evolution")


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    price: Mapped[float]
    price_cents: Mapped[int | None]


class NewProduct(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    price_cents: int = Field(ge=0)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


def show(product: Product) -> dict:
    # Rows written by the previous version of the service may still have no price_cents.
    cents = product.price_cents if product.price_cents is not None else round(product.price * 100)
    return {"id": product.id, "name": product.name, "price": cents / 100, "price_cents": cents}


@app.get("/products")
def list_products(session: SessionDep):
    return [show(product) for product in session.scalars(select(Product).order_by(Product.id))]


@app.post("/products", status_code=201)
def create_product(data: NewProduct, session: SessionDep):
    # Write both columns until no client and no other server reads the old one.
    product = Product(name=data.name, price=data.price_cents / 100, price_cents=data.price_cents)
    session.add(product)
    session.commit()
    return show(product)
```

`inventory-service/steps/m05/examples/migrations/versions/0002_add_price_cents.py`:

```python
"""add price_cents and fill it from price"""
import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"


def upgrade() -> None:
    op.add_column("product", sa.Column("price_cents", sa.Integer(), nullable=True))
    op.execute("UPDATE product SET price_cents = CAST(ROUND(price * 100) AS INTEGER) WHERE price_cents IS NULL")


def downgrade() -> None:
    op.drop_column("product", "price_cents")
```

`inventory-service/steps/m05/examples/migrations/versions/0003_remove_price.py`:

```python
"""require price_cents and remove price"""
import sqlalchemy as sa
from alembic import op

revision = "0003"
down_revision = "0002"


def upgrade() -> None:
    # Servers of the previous version may have written rows after migration 0002.
    op.execute("UPDATE product SET price_cents = CAST(ROUND(price * 100) AS INTEGER) WHERE price_cents IS NULL")
    with op.batch_alter_table("product") as table:
        table.alter_column("price_cents", existing_type=sa.Integer(), nullable=False)
        table.drop_column("price")


def downgrade() -> None:
    op.add_column("product", sa.Column("price", sa.Float(), nullable=True))
    op.execute("UPDATE product SET price = price_cents / 100.0")
    with op.batch_alter_table("product") as table:
        table.alter_column("price", existing_type=sa.Float(), nullable=False)
        table.alter_column("price_cents", existing_type=sa.Integer(), nullable=True)
```

O corpo da requisição está no arquivo `inventory-service/steps/m05/requests/priced-product.json`:

```json
{
  "name": "HDMI cable 2 m",
  "price_cents": 2490
}
```

Execute estes comandos nesta ordem. Cada um é seguido da sua saída:

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini upgrade 0002
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
INFO [alembic.runtime.migration] Running upgrade  -> 0001, create product
INFO [alembic.runtime.migration] Running upgrade 0001 -> 0002, add price_cents and fill it from price
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn data_evolution:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/products
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/priced-product.json"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
[{"id":1,"name":"USB-C cable 1 m","price":12.9,"price_cents":1290},{"id":2,"name":"Desk lamp","price":89.9,"price_cents":8990}]

201 application/json
{"id":3,"name":"HDMI cable 2 m","price":24.9,"price_cents":2490}
```

As linhas antigas receberam o preço em centavos, e o produto novo gravou as duas colunas. Um cliente que só conhece `price` continua funcionando. A migration 0003 não foi aplicada: ela é o último passo, e esta versão do serviço pararia de funcionar depois dela, porque ainda usa `price`. Ela preenche a coluna mais uma vez antes de torná-la obrigatória, já que um servidor antigo pode ter gravado linhas depois da 0002.

## Erros comuns

Uma coluna nova obrigatória sem valor padrão: as linhas que já existem fazem a migration falhar. Expandir e contrair na mesma versão: os servidores antigos quebram. Preencher milhões de linhas em um único UPDATE: a tabela fica bloqueada, então faça em lotes. Recriar uma tabela no SQLite com chaves estrangeiras ligadas: tabelas que se referem a ela podem impedir a mudança.

## Segurança

Antes de contrair, confira nos logs que ninguém usa o campo antigo e guarde um backup: o `downgrade` da 0003 recria `price` a partir dos centavos, mas nem toda remoção pode ser desfeita.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m05/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Adicione `min_quantity` ao seu `Product`, obrigatória e com `server_default="0"`, inclua-a nos modelos de `schemas.py` e crie a segunda migration:

```bash
python -m alembic -c inventory-service/steps/m05/start/migrations/alembic.ini revision --autogenerate --rev-id 0002 -m "add min_quantity"
python -m alembic -c inventory-service/steps/m05/start/migrations/alembic.ini upgrade head
```

Os produtos que você já tinha criado devem aparecer com 0, sem que você mexa neles.

A solução precisa primeiro das suas tabelas. Crie-as e confira se os modelos e as migrations concordam:

```bash
python -m alembic -c inventory-service/steps/m05/solution/migrations/alembic.ini upgrade head
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
INFO [alembic.runtime.migration] Running upgrade  -> 0001, create product and movement
INFO [alembic.runtime.migration] Running upgrade 0001 -> 0002, add min_quantity
```

```bash
python -m alembic -c inventory-service/steps/m05/solution/migrations/alembic.ini check
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
No new upgrade operations detected.
```

Para comparar com a referência, pare o seu servidor e execute a solução:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/solution --host 127.0.0.1 --port 8000
```

Envie estas requisições:

```bash
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/practice-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/practice-product.json"
curl -i -X POST http://127.0.0.1:8000/products/CBL-002/movements -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/entry.json"
curl -i -X POST http://127.0.0.1:8000/products/CBL-002/movements -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/exit.json"
curl http://127.0.0.1:8000/products/CBL-002
curl -i -X DELETE http://127.0.0.1:8000/products/CBL-002
curl http://127.0.0.1:8000/products
```

As respostas, na ordem:

```text
201 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":0,"min_quantity":0}

409 application/json
{"detail":"This SKU already exists."}

201 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":30,"min_quantity":0,"movements":[{"id":1,"change":30}]}

409 application/json
{"detail":"Not enough stock."}

200 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":30,"min_quantity":0,"movements":[{"id":1,"change":30}]}

409 application/json
{"detail":"This product has movements."}

200 application/json
[{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":30,"min_quantity":0}]
```

## Resumo

Expanda, preencha e só então contraia, sempre com a versão antiga e a nova funcionando ao mesmo tempo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Migrations com Alembic](../alembic-migrations/README.pt-BR.md)
