# Modelos ORM declarativos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mapear tabelas com modelos declarativos tipados e colunas Mapped

## Pré-requisitos

[SQLite e SQLAlchemy 2.x](../sqlite-and-sqlalchemy/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

O ORM permite descrever cada tabela como uma classe. Todas herdam de uma `Base`, e `Base.metadata` reúne as tabelas.

`Mapped[int]` dá o tipo da coluna. `Mapped[str | None]` permite NULL; sem `None`, a coluna é NOT NULL. `mapped_column` acrescenta os detalhes: chave primária, tamanho, unicidade, valor padrão.

`CheckConstraint` escreve uma regra no próprio banco. O Pydantic valida o que entra pela API; a constraint protege a tabela de todos os outros caminhos.

## Exemplos

Um modelo para uma prateleira e duas rotas que perguntam ao banco o que foi criado:

O exemplo é o arquivo `inventory-service/steps/m05/examples/orm_models.py`:

```python
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import CheckConstraint, String, create_engine, inspect
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

engine = create_engine(os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///practice.db"))


class Base(DeclarativeBase):
    pass


class Shelf(Base):
    __tablename__ = "shelf"
    __table_args__ = (CheckConstraint("capacity > 0", name="ck_shelf_capacity"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(10), unique=True)
    capacity: Mapped[int] = mapped_column(default=50)
    note: Mapped[str | None]


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield
    engine.dispose()


app = FastAPI(title="ORM models", lifespan=lifespan)


@app.get("/columns")
def read_columns():
    return [{"name": column["name"], "type": str(column["type"]), "nullable": column["nullable"]}
            for column in inspect(engine).get_columns("shelf")]


@app.get("/constraints")
def read_constraints():
    found = inspect(engine)
    return {
        "primaryKey": found.get_pk_constraint("shelf")["constrained_columns"],
        "unique": [item["column_names"] for item in found.get_unique_constraints("shelf")],
        "check": [item["sqltext"] for item in found.get_check_constraints("shelf")],
    }
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn orm_models:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/columns
curl http://127.0.0.1:8000/constraints
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
[{"name":"id","type":"INTEGER","nullable":false},{"name":"code","type":"VARCHAR(10)","nullable":false},{"name":"capacity","type":"INTEGER","nullable":false},{"name":"note","type":"VARCHAR","nullable":true}]

200 application/json
{"primaryKey":["id"],"unique":[["code"]],"check":["capacity > 0"]}
```

O banco confirma o modelo: só `note` aceita NULL, `code` é único e a conferência de `capacity` existe na tabela. `capacity` tem o padrão 50, mas esse padrão é do Python e não aparece na tabela.

## Erros comuns

Mudar o modelo e esperar que a tabela mude: `create_all` cria tabelas que faltam e nunca altera uma existente, o que é trabalho das migrations. Uma classe sem chave primária: o SQLAlchemy a recusa. Usar o modelo do ORM como corpo da requisição: mantenha modelos do Pydantic para a API.

## Segurança

Repita no banco as regras importantes. Uma conferência só no código pode ser contornada por um script, por outro serviço ou por duas requisições ao mesmo tempo.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m05/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Crie `models.py` com `Base` e `Product`: `id`, `sku` com tamanho 7 e único, `name` com tamanho 80 e `quantity` com uma conferência que recusa valores negativos. Crie as tabelas no lifespan com `Base.metadata.create_all(engine)`.

## Resumo

Uma classe por tabela, `Mapped` para tipos e NULL, e constraints para as regras que precisam valer sempre.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: SQLite e SQLAlchemy 2.x](../sqlite-and-sqlalchemy/README.pt-BR.md) · [Próxima: Uma sessão por requisição](../session-per-request/README.pt-BR.md)
