# Measuring Performance

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Measure latency locally and find slow queries and endpoints

## Prerequisites

[Middleware and Request Timing](../middleware/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Measure before changing anything. The average hides the problem, so look at the median, which is the usual experience, and at the p95: 95% of the requests are faster than it, and 5% are slower.

In an API with a database, the most common cause is the number of queries. The N+1 problem appears when the code reads a list and then makes one more query for each item. Counting the queries of a request shows it with certainty, on any machine.

`EXPLAIN QUERY PLAN` shows how SQLite finds the rows. `SCAN` reads the entire table; `SEARCH` uses an index or the key.

## Examples

The example has 20 products, each with its supplier, and a header with the number of queries. The file `measure.py` measures the time:

The example is the file `inventory-service/steps/m08/examples/slow_queries.py`:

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

Run the example in one terminal:

```bash
python -m uvicorn slow_queries:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i http://127.0.0.1:8000/slow
curl -i http://127.0.0.1:8000/fast
curl http://127.0.0.1:8000/query-plan
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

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

The two routes give the same answer, but the first made 21 queries: 1 for the list and 20 for the suppliers. `joinedload` brought everything in 1. The plan shows that the search by name reads the whole table.

With the server running, measure the two routes from the second terminal:

```bash
python inventory-service/steps/m08/examples/measure.py /slow
python inventory-service/steps/m08/examples/measure.py /fast
```

The times depend on your computer, but the second should be clearly lower.

## Common errors

Measuring only the first request: it includes connections and preparation. Comparing with 20 rows and concluding about a million: the difference grows with the data. Creating an index for everything: each one makes the writing slower. Optimizing the code when the time is in the database.

## Safety

Make load tests only against your own local server: against another service, they are an attack. A header with the number of queries is useful in development; in production, leave this number in the log.

## Guided activity

Work in the file `inventory-service/steps/m08/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

GET /products has the header `X-Query-Count`, and it shows 4 for 3 products. Correct the route with `joinedload` and confirm 1. Then use `measure.py` with `/products` before and after.

## Summary

Measure, find the cause, change one thing and measure again.

## Navigation

[Guide](../../../README.md) · [Previous: Middleware and Request Timing](../middleware/README.md) · [Next: Workers, Concurrency and Limits](../workers-and-concurrency/README.md)
