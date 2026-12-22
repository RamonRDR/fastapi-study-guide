# SQLite y SQLAlchemy 2.x

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conectarse a una base de datos SQLite local mediante un engine de SQLAlchemy 2.x

## Prerrequisitos

[Respuestas vacías y condicionales](../../m04/conditional-responses/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Hasta ahora los datos desaparecían cuando el servidor se detenía. Una base de datos los guarda. SQLite es una base de datos completa en un solo archivo, viene con Python y no necesita servidor, lo que es ideal para estudiar.

SQLAlchemy es la biblioteca que habla con la base de datos. Su punto de partida es el engine: conoce la dirección y mantiene un conjunto de conexiones. La dirección `sqlite:///practice.db` significa un archivo en la carpeta donde ejecutas el servidor. El archivo se abre solo en el primer uso.

`engine.begin()` abre una transacción y la guarda al final; `engine.connect()` basta para leer. En `text`, los valores entran por nombres con dos puntos, como `:minimum`.

## Ejemplos

El ejemplo crea una tabla al iniciar, pone dos filas en ella y las lee con SQL:

El ejemplo es el archivo `inventory-service/steps/m05/examples/sqlite_and_sqlalchemy.py`:

```python
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import create_engine, text

DATABASE_URL = os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///practice.db")
engine = create_engine(DATABASE_URL)


@asynccontextmanager
async def lifespan(app: FastAPI):
    with engine.begin() as connection:
        connection.execute(text("DROP TABLE IF EXISTS stock"))
        connection.execute(text("CREATE TABLE stock (sku TEXT PRIMARY KEY, quantity INTEGER NOT NULL)"))
        connection.execute(
            text("INSERT INTO stock (sku, quantity) VALUES (:sku, :quantity)"),
            [{"sku": "CBL-001", "quantity": 120}, {"sku": "LMP-001", "quantity": 15}],
        )
    yield
    engine.dispose()


app = FastAPI(title="SQLite and SQLAlchemy", lifespan=lifespan)


@app.get("/database")
def read_database():
    with engine.connect() as connection:
        total = connection.scalar(text("SELECT count(*) FROM stock"))
    return {"dialect": engine.dialect.name, "driver": engine.dialect.driver, "rows": total}


@app.get("/stock")
def read_stock(minimum: int = 0):
    query = text("SELECT sku, quantity FROM stock WHERE quantity >= :minimum ORDER BY sku")
    with engine.connect() as connection:
        rows = connection.execute(query, {"minimum": minimum}).mappings().all()
    return [dict(row) for row in rows]
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn sqlite_and_sqlalchemy:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/database
curl http://127.0.0.1:8000/stock
curl "http://127.0.0.1:8000/stock?minimum=100"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"dialect":"sqlite","driver":"pysqlite","rows":2}

200 application/json
[{"sku":"CBL-001","quantity":120},{"sku":"LMP-001","quantity":15}]

200 application/json
[{"sku":"CBL-001","quantity":120}]
```

Las dos filas vinieron del archivo. Cada inicio de este ejemplo borra y crea la tabla de nuevo, para que veas siempre el mismo resultado. El archivo `practice.db` queda en la carpeta del repositorio, y Git lo ignora.

## Errores comunes

Una f-string para construir SQL: usa parámetros. Un cambio que desaparece: se hizo con `connect()` sin un commit. Una base de datos nueva y vacía que nadie esperaba: la dirección es relativa, así que el servidor se inició desde otra carpeta. Database is locked: otro programa está escribiendo en el mismo archivo.

## Seguridad

Los parámetros son la protección contra la inyección de SQL: el valor viaja por separado y nunca se convierte en SQL. La variable `PRACTICE_DATABASE_URL` puede cambiar la dirección, pero estos ejemplos borran sus tablas, así que nunca la apuntes a datos que quieras conservar.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m05/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Comprueba que la aplicación responde:

```bash
curl http://127.0.0.1:8000/health
```

Crea `database.py` con un engine cuya dirección viene de `INVENTORY_DATABASE_URL` y, por defecto, es `sqlite:///inventory.db`. Añade una ruta GET /database que ejecuta `SELECT 1` y devuelve el resultado.

## Resumen

El engine conoce la dirección y mantiene las conexiones, y los valores siempre viajan como parámetros.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Modelos ORM declarativos](../orm-models/README.es.md)
