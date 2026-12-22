# Migrations com Alembic

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Criar, aplicar e reverter migrations de schema com o Alembic

## Pré-requisitos

[De objetos ORM a modelos de resposta](../orm-to-response-models/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

`create_all` não muda uma tabela que já existe. Uma migration muda: é um pequeno arquivo Python, guardado no Git, que leva o banco de uma versão à seguinte com `upgrade` e de volta com `downgrade`.

Cada arquivo cita o anterior em `down_revision`, o que forma uma corrente. O Alembic registra na tabela `alembic_version` em que ponto o banco está e executa só o que falta.

`env.py` liga o Alembic à sua engine e a `Base.metadata`. Com isso, `revision --autogenerate` compara os modelos com o banco e escreve um rascunho da migration, e `check` diz se ainda falta algo.

## Exemplos

O modelo final, o arquivo `env.py` e a primeira migration. A pasta também tem a configuração em `alembic.ini` e mais duas migrations, que são o assunto da próxima lição:

O exemplo é o arquivo `inventory-service/steps/m05/examples/catalog.py`:

```python
"""The tables that the application needs after the last migration."""
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80))
    price_cents: Mapped[int]
```

`inventory-service/steps/m05/examples/migrations/env.py`:

```python
"""Alembic runs this file for every command."""
import os
from logging.config import fileConfig

from alembic import context
from sqlalchemy import create_engine

from catalog import Base

fileConfig(context.config.config_file_name)
engine = create_engine(os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///migrations.db"))

with engine.connect() as connection:
    # SQLite cannot change most columns in place, so batch mode copies the table.
    context.configure(connection=connection, target_metadata=Base.metadata, render_as_batch=True)
    with context.begin_transaction():
        context.run_migrations()
```

`inventory-service/steps/m05/examples/migrations/versions/0001_create_product.py`:

```python
"""create product"""
import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None


def upgrade() -> None:
    product = op.create_table(
        "product",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(80), nullable=False),
        sa.Column("price", sa.Float(), nullable=False),
    )
    # Practice rows, so that the next migrations have data to keep.
    op.bulk_insert(product, [{"name": "USB-C cable 1 m", "price": 12.9}, {"name": "Desk lamp", "price": 89.9}])


def downgrade() -> None:
    op.drop_table("product")
```

Execute estes comandos nesta ordem. Cada um é seguido da sua saída:

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini upgrade 0001
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
INFO [alembic.runtime.migration] Running upgrade  -> 0001, create product
```

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini current
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
0001
```

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini upgrade head
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
INFO [alembic.runtime.migration] Running upgrade 0001 -> 0002, add price_cents and fill it from price
INFO [alembic.runtime.migration] Running upgrade 0002 -> 0003, require price_cents and remove price
```

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini check
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
No new upgrade operations detected.
```

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini history
```

```text
0002 -> 0003 (head), require price_cents and remove price
0001 -> 0002, add price_cents and fill it from price
<base> -> 0001, create product
```

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini downgrade base
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
INFO [alembic.runtime.migration] Running downgrade 0003 -> 0002, require price_cents and remove price
INFO [alembic.runtime.migration] Running downgrade 0002 -> 0001, add price_cents and fill it from price
INFO [alembic.runtime.migration] Running downgrade 0001 -> , create product
```

## Resultados esperados

O banco subiu um passo, depois foi até a última versão e, por fim, voltou a ficar vazio. `check` comparou as três migrations com o modelo e não achou diferença. Tudo aconteceu no arquivo `migrations.db`.

## Erros comuns

Editar uma migration que outras pessoas já aplicaram: o banco delas não vai executá-la de novo, então crie uma nova. Confiar no rascunho sem ler: o autogenerate vê uma coluna renomeada como uma removida e outra adicionada, o que perde os dados, e não vê mudanças em check constraints. Table already exists: o banco foi criado com `create_all`; na prática, apague o arquivo e comece pelas migrations.

## Segurança

`downgrade` pode apagar colunas e tabelas com tudo o que há nelas. Antes de migrar dados reais, faça um backup e teste a migration em uma cópia. No SQLite, uma migration que falha no meio pode deixar parte das mudanças.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m05/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Copie a pasta `inventory-service/steps/m05/examples/migrations` para dentro de `start` e apague os arquivos da pasta `versions` dela. Em `env.py`, importe `engine` do seu `database.py` e `Base` do seu `models.py`, em vez de criá-los ali. Tire o `create_all` do lifespan, apague `inventory.db` e execute:

```bash
python -m alembic -c inventory-service/steps/m05/start/migrations/alembic.ini revision --autogenerate --rev-id 0001 -m "create product and movement"
python -m alembic -c inventory-service/steps/m05/start/migrations/alembic.ini upgrade head
```

Leia o arquivo gerado antes do segundo comando e depois crie um produto para testar.

## Resumo

Os modelos dizem como o banco deve ser, e as migrations, versionadas no Git, o levam até lá.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: De objetos ORM a modelos de resposta](../orm-to-response-models/README.pt-BR.md) · [Próxima: Evoluindo dados com segurança](../data-evolution/README.pt-BR.md)
