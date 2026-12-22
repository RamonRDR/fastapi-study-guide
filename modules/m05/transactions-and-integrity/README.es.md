# Transacciones, restricciones y errores de integridad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Confirmar y deshacer transacciones y convertir errores de integridad en respuestas 409

## Prerrequisitos

[Relaciones y estrategias de carga](../relationships/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una transacción une varios cambios: o se guardan todos o ninguno. `session.commit()` confirma y `session.rollback()` deshace. `with session.begin()` lo hace por ti: confirma al final y deshace si una excepción pasa por él.

Cuando un cambio rompe una restricción, SQLAlchemy lanza `IntegrityError`. Para el cliente, eso suele ser un 409: la solicitud está bien formada, pero entra en conflicto con los datos.

Deja que decida la base de datos. Preguntar primero si el nombre existe e insertar después deja un intervalo en el que otra solicitud puede insertar el mismo nombre.

## Ejemplos

Crear un lugar y transferir unidades entre dos lugares:

El ejemplo es el archivo `inventory-service/steps/m05/examples/transactions_and_integrity.py`:

```python
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query, Response
from pydantic import BaseModel, Field
from sqlalchemy import CheckConstraint, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Mapped, mapped_column

from database import Base, SessionDep, practice_tables


class Stock(Base):
    __tablename__ = "stock"
    __table_args__ = (CheckConstraint("quantity >= 0", name="ck_stock_quantity"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    place: Mapped[str] = mapped_column(unique=True)
    quantity: Mapped[int]


class NewStock(BaseModel):
    place: str = Field(min_length=1, max_length=40)
    quantity: int = Field(ge=0)


app = FastAPI(title="Transactions", lifespan=practice_tables(lambda: [
    Stock(place="north", quantity=30), Stock(place="south", quantity=5),
]))


@app.get("/stock")
def read_stock(session: SessionDep):
    return {row.place: row.quantity for row in session.scalars(select(Stock).order_by(Stock.id))}


@app.post("/stock", status_code=201)
def create_stock(data: NewStock, session: SessionDep):
    session.add(Stock(**data.model_dump()))
    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise HTTPException(409, "This place already exists.") from error
    return data


@app.post("/transfers", status_code=204)
def transfer(source: str, target: str, quantity: Annotated[int, Query(ge=1)], session: SessionDep):
    try:
        with session.begin():
            for place, change in ((target, quantity), (source, -quantity)):
                changed = session.execute(
                    update(Stock).where(Stock.place == place).values(quantity=Stock.quantity + change))
                if changed.rowcount == 0:
                    raise HTTPException(404, f"Unknown place: {place}.")
    except IntegrityError as error:
        raise HTTPException(409, "Not enough stock.") from error
    return Response(status_code=204)
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m05/requests/place.json`:

```json
{
  "place": "north",
  "quantity": 8
}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn transactions_and_integrity:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i -X POST http://127.0.0.1:8000/stock -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/place.json"
curl -i -X POST "http://127.0.0.1:8000/transfers?source=north&target=south&quantity=10"
curl http://127.0.0.1:8000/stock
curl -i -X POST "http://127.0.0.1:8000/transfers?source=north&target=south&quantity=500"
curl -i -X POST "http://127.0.0.1:8000/transfers?source=west&target=south&quantity=1"
curl http://127.0.0.1:8000/stock
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
409 application/json
{"detail":"This place already exists."}

204

200 application/json
{"north":20,"south":15}

409 application/json
{"detail":"Not enough stock."}

404 application/json
{"detail":"Unknown place: west."}

200 application/json
{"north":20,"south":15}
```

La transferencia de 500 ya había sumado unidades en south cuando falló la comprobación de north. La transacción deshizo los dos cambios, y lo mismo ocurrió en el 404 del lugar desconocido: la última lectura es igual a la anterior a los dos errores.

## Errores comunes

Un `commit` después de cada paso: un error en medio deja la mitad de la operación guardada. Usar la sesión después de un `IntegrityError` sin `rollback`: se niega a continuar. Leer la cantidad, restar en Python y guardar: dos solicitudes pueden leer el mismo valor, así que deja que calcule el UPDATE, como en `Stock.quantity + change`.

## Seguridad

El mensaje de `IntegrityError` contiene el SQL y los valores. Regístralo en el log del servidor si lo necesitas y envía al cliente un texto tuyo. Como también pueden fallar otras restricciones, elige el mensaje solo cuando sepas cuál puede ser.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m05/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Crea POST /products/{sku}/movements, que cambia la cantidad y guarda el movimiento en una transacción. Responde 409 para inventario insuficiente, para un SKU repetido y para borrar un producto que tiene movimientos.

## Resumen

Agrupa lo que debe ocurrir junto, deja que decidan las restricciones y convierte `IntegrityError` en 409.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Relaciones y estrategias de carga](../relationships/README.es.md) · [Siguiente: De objetos ORM a modelos de respuesta](../orm-to-response-models/README.es.md)
