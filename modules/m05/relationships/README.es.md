# Relaciones y estrategias de carga

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Modelar relaciones uno-a-muchos y evitar consultas N+1 con estrategias de carga

## Prerrequisitos

[CRUD con select, insert, update y delete](../crud-statements/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una categoría tiene muchos productos. En la base de datos, el producto guarda el `category_id`, una clave foránea. En Python, `relationship` ofrece `category.products` y `product.category`, y `back_populates` mantiene los dos lados de acuerdo.

Por defecto, los objetos relacionados se cargan solo cuando los tocas. Es cómodo, pero en una lista significa una consulta para la lista y otra más para cada elemento: el problema N+1.

`selectinload` pide todos los objetos relacionados en una única segunda consulta. Para un lado muchos-a-uno, como `product.category`, `joinedload` trae todo en una consulta con JOIN.

## Ejemplos

La misma lista con las dos formas de carga y un contador de consultas en la sesión:

El ejemplo es el archivo `inventory-service/steps/m05/examples/relationships.py`:

```python
from typing import Literal

from fastapi import FastAPI
from sqlalchemy import ForeignKey, event, select
from sqlalchemy.orm import Mapped, Session, mapped_column, relationship, selectinload

from database import Base, SessionDep, practice_tables


class Category(Base):
    __tablename__ = "category"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    products: Mapped[list["Product"]] = relationship(back_populates="category", order_by="Product.id")


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    category_id: Mapped[int] = mapped_column(ForeignKey("category.id"), index=True)
    category: Mapped[Category] = relationship(back_populates="products")


app = FastAPI(title="Relationships", lifespan=practice_tables(lambda: [
    Category(name="cables", products=[Product(name="USB-C cable 1 m"), Product(name="HDMI cable 2 m")]),
    Category(name="lighting", products=[Product(name="Desk lamp")]),
    Category(name="tools", products=[]),
]))


@event.listens_for(Session, "do_orm_execute")
def count_queries(state):
    state.session.info["queries"] = state.session.info.get("queries", 0) + 1


@app.get("/categories")
def list_categories(session: SessionDep, loading: Literal["lazy", "selectin"] = "lazy"):
    query = select(Category).order_by(Category.id)
    if loading == "selectin":
        query = query.options(selectinload(Category.products))
    categories = {c.name: [p.name for p in c.products] for c in session.scalars(query)}
    return {"queries": session.info["queries"], "categories": categories}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn relationships:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/categories
curl "http://127.0.0.1:8000/categories?loading=selectin"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"queries":4,"categories":{"cables":["USB-C cable 1 m","HDMI cable 2 m"],"lighting":["Desk lamp"],"tools":[]}}

200 application/json
{"queries":2,"categories":{"cables":["USB-C cable 1 m","HDMI cable 2 m"],"lighting":["Desk lamp"],"tools":[]}}
```

El contenido es el mismo, pero hubo 4 consultas contra 2. Con 100 categorías serían 101 contra 2.

## Errores comunes

No notar el N+1 porque la tabla de práctica es pequeña: cuenta las consultas, como aquí, o activa `create_engine(..., echo=True)`. Cargar siempre todo: carga solo lo que usa la respuesta. Usar una relación después de cerrar la sesión: SQLAlchemy lanza DetachedInstanceError.

## Seguridad

Una lista que carga sus relaciones sin límite puede traer la mitad de la base de datos. Conserva la paginación incluso con una estrategia de carga eficiente.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m05/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Crea el modelo `Movement`, con `product_id` como clave foránea indexada y `change`, y conéctalo a `Product`. Haz que GET /products/{sku} incluya los movimientos, cargados con `selectinload`. Al reiniciar, `create_all` crea la tabla que falta.

## Resumen

La clave foránea guarda el vínculo, `relationship` lo recorre, y la estrategia de carga decide cuántas consultas se hacen.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: CRUD con select, insert, update y delete](../crud-statements/README.es.md) · [Siguiente: Transacciones, restricciones y errores de integridad](../transactions-and-integrity/README.es.md)
