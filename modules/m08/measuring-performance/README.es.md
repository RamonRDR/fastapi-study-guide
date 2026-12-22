# Medir el rendimiento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Medir la latencia localmente y encontrar consultas y endpoints lentos

## Prerrequisitos

[Middleware y tiempo de solicitud](../middleware/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Mide antes de cambiar nada. El promedio esconde el problema, así que mira la mediana, que es la experiencia habitual, y el p95: el 95% de las solicitudes son más rápidas que él, y el 5% son más lentas.

En una API con base de datos, la causa más común es el número de consultas. El problema N+1 aparece cuando el código lee una lista y después hace una consulta más por cada elemento. Contar las consultas de una solicitud lo muestra con certeza, en cualquier máquina.

`EXPLAIN QUERY PLAN` muestra cómo SQLite encuentra las filas. `SCAN` lee la tabla entera; `SEARCH` usa un índice o la clave.

## Ejemplos

El ejemplo tiene 20 productos, cada uno con su proveedor, y un header con el número de consultas. El archivo `measure.py` mide el tiempo:

El ejemplo es el archivo `inventory-service/steps/m08/examples/slow_queries.py`:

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

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn slow_queries:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i http://127.0.0.1:8000/slow
curl -i http://127.0.0.1:8000/fast
curl http://127.0.0.1:8000/query-plan
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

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

Las dos rutas dan la misma respuesta, pero la primera hizo 21 consultas: 1 para la lista y 20 para los proveedores. `joinedload` lo trajo todo en 1. El plan muestra que la búsqueda por nombre lee la tabla entera.

Con el servidor en marcha, mide las dos rutas desde la segunda terminal:

```bash
python inventory-service/steps/m08/examples/measure.py /slow
python inventory-service/steps/m08/examples/measure.py /fast
```

Los tiempos dependen de tu computadora, pero el segundo debe ser claramente menor.

## Errores comunes

Medir solo la primera solicitud: incluye conexiones y preparación. Comparar con 20 filas y concluir sobre un millón: la diferencia crece con los datos. Crear un índice para todo: cada uno hace más lenta la escritura. Optimizar el código cuando el tiempo está en la base de datos.

## Seguridad

Haz pruebas de carga solo contra tu propio servidor local: contra otro servicio, son un ataque. Un header con el número de consultas es útil en desarrollo; en producción, deja ese número en el log.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m08/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

GET /products tiene el header `X-Query-Count`, y muestra 4 para 3 productos. Corrige la ruta con `joinedload` y confirma 1. Después usa `measure.py` con `/products` antes y después.

## Resumen

Mide, encuentra la causa, cambia una cosa y mide de nuevo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Middleware y tiempo de solicitud](../middleware/README.es.md) · [Siguiente: Workers, concurrencia y límites](../workers-and-concurrency/README.es.md)
