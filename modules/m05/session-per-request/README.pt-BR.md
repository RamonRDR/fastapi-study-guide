# Uma sessão por requisição

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fornecer uma sessão por requisição com uma dependência com yield e sempre fechá-la

## Pré-requisitos

[Modelos ORM declarativos](../orm-models/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma sessão é a área de trabalho do ORM. Ela carrega objetos, percebe as mudanças e as envia ao banco em uma transação. A engine é uma para a aplicação inteira; a sessão é curta e pertence a uma requisição.

A dependência com `yield` se encaixa aqui: ela abre a sessão, entrega-a à rota e, no fim, o `with` a fecha e devolve a conexão ao conjunto, mesmo depois de um erro. O que não foi confirmado com `commit` é desfeito.

`SessionDep` dá um nome à declaração. Os próximos exemplos deste módulo reaproveitam o arquivo `database.py`.

## Exemplos

A rota recebe a sessão e só faz sua consulta:

O exemplo é o arquivo `inventory-service/steps/m05/examples/session_per_request.py`:

```python
from fastapi import FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Mapped, mapped_column

from database import Base, SessionDep, practice_tables


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str]


app = FastAPI(title="Session per request", lifespan=practice_tables(lambda: [
    Product(sku="CBL-001", name="USB-C cable 1 m"),
    Product(sku="LMP-001", name="Desk lamp"),
]))


@app.get("/products/{sku}")
def read_product(sku: str, session: SessionDep):
    product = session.scalar(select(Product).where(Product.sku == sku))
    if product is None:
        raise HTTPException(404, "Product not found.")
    return {"id": product.id, "sku": product.sku, "name": product.name}
```

`inventory-service/steps/m05/examples/database.py`:

```python
"""Engine, base class and session shared by the next examples."""
import os
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends
from sqlalchemy import MetaData, create_engine, event
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

engine = create_engine(os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///practice.db"))
SessionLocal = sessionmaker(engine)


class Base(DeclarativeBase):
    pass


@event.listens_for(engine, "connect")
def enable_foreign_keys(connection, record):
    connection.execute("PRAGMA foreign_keys = ON")


def get_session():
    with SessionLocal() as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


def practice_tables(make_rows):
    """Lifespan for practice only: every start deletes all tables and creates the rows again."""
    @asynccontextmanager
    async def lifespan(app):
        old = MetaData()
        old.reflect(engine)
        old.drop_all(engine)
        Base.metadata.create_all(engine)
        with SessionLocal.begin() as session:
            session.add_all(make_rows())
        yield
        engine.dispose()
    return lifespan
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn session_per_request:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/products/CBL-001
curl http://127.0.0.1:8000/products/LMP-001
curl -i http://127.0.0.1:8000/products/ZZZ-999
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"id":1,"sku":"CBL-001","name":"USB-C cable 1 m"}

200 application/json
{"id":2,"sku":"LMP-001","name":"Desk lamp"}

404 application/json
{"detail":"Product not found."}
```

Cada requisição teve sua própria sessão. No 404, `HTTPException` encerrou a rota e a sessão foi fechada do mesmo jeito.

## Erros comuns

Uma sessão global para todos: as requisições misturam suas mudanças, e a sessão não é segura para uso simultâneo. Esquecer o `commit` depois de gravar: a resposta parece certa, mas o dado não é salvo. Abrir uma sessão dentro de cada função: as partes de uma operação deixam de dividir a mesma transação.

## Segurança

O SQLite só confere chaves estrangeiras quando pedimos, em cada conexão; é esse o motivo do PRAGMA em `database.py`. A função `practice_tables` apaga todas as tabelas quando o servidor inicia: ela é só para estes exemplos e não deve ir para uma aplicação real.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m05/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Coloque `SessionLocal`, `get_session` e `SessionDep` no seu `database.py`, com o PRAGMA das chaves estrangeiras. Faça GET /products/{sku} ler o produto pela sessão. A tabela ainda está vazia, então espere 404.

## Resumo

Uma engine por aplicação, uma sessão por requisição, sempre fechada pela dependência.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Modelos ORM declarativos](../orm-models/README.pt-BR.md) · [Próxima: CRUD com select, insert, update e delete](../crud-statements/README.pt-BR.md)
