# Modelos separados de entrada y salida

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diseñar modelos de creación, actualización y lectura para que los clientes nunca reciban campos internos

## Prerrequisitos

[Validadores de campo y de modelo](../validators/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Lo que el cliente puede enviar no es lo mismo que puede leer. Al crear, todavía no hay id; al leer, el id aparece y el costo del proveedor no debe aparecer.

Por eso cada operación tiene su modelo: `ProductCreate`, `ProductUpdate` y `ProductRead`. Una clase base guarda los campos comunes, así que las reglas se escriben una sola vez.

`extra="forbid"` hace que la entrada rechace campos desconocidos. Sin eso, Pydantic los ignora en silencio, y el cliente cree que se aceptaron.

## Ejemplos

La fila guardada tiene un costo que ningún modelo de salida declara:

El ejemplo es el archivo `inventory-service/steps/m02/examples/input_output_models.py`:

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="Input and output models")


class ProductBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    price_cents: int = Field(gt=0)


class ProductCreate(ProductBase):
    sku: str


class ProductUpdate(ProductBase):
    pass


class ProductRead(BaseModel):
    id: int
    sku: str
    name: str
    price_cents: int


rows = {}


@app.post("/products", status_code=201)
def create_product(product: ProductCreate) -> ProductRead:
    row = {"id": len(rows) + 1, "supplier_cost_cents": 700, **product.model_dump()}
    rows[row["id"]] = row
    return ProductRead(**row)


@app.put("/products/{product_id}")
def replace_product(product_id: int, product: ProductUpdate) -> ProductRead:
    if product_id not in rows:
        raise HTTPException(404, "Product not found.")
    rows[product_id].update(product.model_dump())
    return ProductRead(**rows[product_id])
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/create.json`:

```json
{
  "sku": "CBL-002",
  "name": "HDMI cable 2 m",
  "price_cents": 2490
}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/create-extra.json`:

```json
{
  "sku": "CBL-003",
  "name": "HDMI cable 3 m",
  "price_cents": 2990,
  "id": 99
}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/replace.json`:

```json
{
  "name": "HDMI cable 2 m, black",
  "price_cents": 2590
}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn input_output_models:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/create.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/create-extra.json"
curl -X PUT http://127.0.0.1:8000/products/1 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/replace.json"
curl -i -X PUT http://127.0.0.1:8000/products/9 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/replace.json"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
201 application/json
{"id":1,"sku":"CBL-002","name":"HDMI cable 2 m","price_cents":2490}

422 application/json
{"detail":[{"type":"extra_forbidden","loc":["body","id"],"msg":"Extra inputs are not permitted","input":99}]}

200 application/json
{"id":1,"sku":"CBL-002","name":"HDMI cable 2 m, black","price_cents":2590}

404 application/json
{"detail":"Product not found."}
```

El cliente recibió un id que no eligió, y el costo nunca apareció. El intento de elegir el id se rechazó con `extra_forbidden`. El PUT conservó el id y el SKU, porque `ProductUpdate` no los tiene. El PUT a un producto que no existe recibió 404.

## Errores comunes

Un modelo para todo, con muchos campos opcionales: nadie sabe qué es obligatorio en cada operación. El modelo de lectura hereda del modelo de creación: las reglas de entrada llegan a la salida, y los datos antiguos que rompen una regla nueva dejan de poder leerse. Copiar el cuerpo completo a la fila guardada sin un modelo de entrada: el cliente podría rellenar campos internos.

## Seguridad

Dejar que el cliente rellene campos como id, dueño o costo es un fallo conocido, llamado mass assignment. Un modelo de entrada separado, que enumera lo que se acepta, lo evita.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m02/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Separa `NewProduct` en `ProductCreate` y `ProductRead`. El modelo de lectura no debe tener `supplier_cost_cents`. Haz que el modelo de creación rechace campos extra y devuelve `ProductRead` en POST /products.

## Resumen

Un modelo por intención: lo que entra, lo que cambia y lo que sale.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Validadores de campo y de modelo](../validators/README.es.md) · [Siguiente: Filtrar la salida con response_model](../response-model/README.es.md)
