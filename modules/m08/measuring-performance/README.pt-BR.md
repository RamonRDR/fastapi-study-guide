# Medindo desempenho

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Medir a latência localmente e encontrar consultas e endpoints lentos

## Pré-requisitos

[Middleware e tempo de requisição](../middleware/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Meça antes de mudar qualquer coisa. A média esconde o problema, então olhe a mediana, que é a experiência comum, e o p95: 95% das requisições são mais rápidas que ele, e 5% são mais lentas.

Em uma API com banco, a causa mais comum é o número de consultas. O problema N+1 aparece quando o código lê uma lista e depois faz mais uma consulta para cada item. Contar as consultas de uma requisição mostra isso com certeza, em qualquer máquina.

`EXPLAIN QUERY PLAN` mostra como o SQLite encontra as linhas. `SCAN` lê a tabela inteira; `SEARCH` usa um índice ou a chave.

## Exemplos

O exemplo tem 20 produtos, cada um com o seu fornecedor, e um header com o número de consultas. O arquivo `measure.py` mede o tempo:

O exemplo é o arquivo `inventory-service/steps/m08/examples/slow_queries.py`:

```python
import os
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, Response
from sqlalchemy import ForeignKey, create_engine, event, func, select, text
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, joinedload, mapped_column, relationship

engine = create_engine(os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///practice.db"))


class Base(DeclarativeBase):
    pass


class Supplier(Base):
    __tablename__ = "m08_supplier"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]


class Product(Base):
    __tablename__ = "m08_product"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    supplier_id: Mapped[int] = mapped_column(ForeignKey("m08_supplier.id"))
    supplier: Mapped[Supplier] = relationship()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        if not session.scalar(select(func.count()).select_from(Product)):
            session.add_all(Product(name=f"Product {n}", supplier=Supplier(name=f"Supplier {n}")) for n in range(1, 21))
            session.commit()
    yield


app = FastAPI(title="Slow queries", lifespan=lifespan)


@event.listens_for(engine, "before_cursor_execute")
def count_query(connection, *_):
    connection.info["queries"] = connection.info.get("queries", 0) + 1


def get_session():
    with Session(engine) as session:
        info = session.connection().info
        info["queries"] = 0
        yield session


Database = Annotated[Session, Depends(get_session)]


def answer(products, session: Session, response: Response):
    names = [product.supplier.name for product in products]
    response.headers["X-Query-Count"] = str(session.connection().info["queries"])
    return {"products": len(names)}


@app.get("/slow")
def slow(session: Database, response: Response):
    return answer(session.scalars(select(Product)).all(), session, response)


@app.get("/fast")
def fast(session: Database, response: Response):
    return answer(session.scalars(select(Product).options(joinedload(Product.supplier))).all(), session, response)


@app.get("/query-plan")
def query_plan(session: Database):
    plan = "EXPLAIN QUERY PLAN SELECT * FROM m08_product WHERE "
    return {"by_name": session.execute(text(plan + "name = 'Product 7'")).first().detail,
            "by_id": session.execute(text(plan + "id = 7")).first().detail}
```

`inventory-service/steps/m08/examples/measure.py`:

```python
"""Send 200 requests to one local path and print the latency: python measure.py /slow"""
import statistics
import sys
import time

import httpx2

path = sys.argv[1] if len(sys.argv) > 1 else "/"
with httpx2.Client(base_url="http://127.0.0.1:8000", trust_env=False) as client:
    client.get(path).raise_for_status()  # The first request also prepares the connection.
    times = []
    for _ in range(200):
        start = time.perf_counter()
        client.get(path).raise_for_status()
        times.append((time.perf_counter() - start) * 1000)
cuts = statistics.quantiles(times, n=100)
print(f"{path}: median {cuts[49]:.1f} ms, p95 {cuts[94]:.1f} ms, maximum {max(times):.1f} ms")
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn slow_queries:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i http://127.0.0.1:8000/slow
curl -i http://127.0.0.1:8000/fast
curl http://127.0.0.1:8000/query-plan
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
x-query-count: 21
{"products":20}

200 application/json
x-query-count: 1
{"products":20}

200 application/json
{"by_name":"SCAN m08_product","by_id":"SEARCH m08_product USING INTEGER PRIMARY KEY (rowid=?)"}
```

As duas rotas dão a mesma resposta, mas a primeira fez 21 consultas: 1 para a lista e 20 para os fornecedores. `joinedload` trouxe tudo em 1. O plano mostra que a busca por nome lê a tabela inteira.

Com o servidor rodando, meça as duas rotas no segundo terminal:

```bash
python inventory-service/steps/m08/examples/measure.py /slow
python inventory-service/steps/m08/examples/measure.py /fast
```

Os tempos dependem do seu computador, mas o segundo deve ser claramente menor.

## Erros comuns

Medir só a primeira requisição: ela inclui conexões e preparação. Comparar com 20 linhas e concluir sobre um milhão: a diferença cresce com os dados. Criar um índice para tudo: cada um deixa a escrita mais lenta. Otimizar o código quando o tempo está no banco.

## Segurança

Faça testes de carga só contra o seu próprio servidor local: contra outro serviço, eles são um ataque. Um header com o número de consultas é útil no desenvolvimento; em produção, deixe esse número no log.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m08/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

GET /products tem o header `X-Query-Count`, e ele mostra 4 para 3 produtos. Corrija a rota com `joinedload` e confirme 1. Depois use `measure.py` com `/products` antes e depois.

## Resumo

Meça, encontre a causa, mude uma coisa e meça de novo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Middleware e tempo de requisição](../middleware/README.pt-BR.md) · [Próxima: Workers, concorrência e limites](../workers-and-concurrency/README.pt-BR.md)
