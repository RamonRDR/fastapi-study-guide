# Modelos de Pydantic v2

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Definir modelos de Pydantic v2 con campos tipados y crear instancias a partir de JSON

## Prerrequisitos

[Orden de rutas, conflictos y semántica de los métodos](../../m01/route-order-and-methods/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Un modelo de Pydantic es una clase con campos tipados. Crear una instancia comprueba y convierte los datos, así que un objeto que existe es un objeto con datos válidos.

Hay tres entradas comunes: argumentos con nombre, `model_validate` para un diccionario y `model_validate_json` para un texto JSON. La salida es `model_dump`, que devuelve un diccionario, o `model_dump_json`, que devuelve texto.

FastAPI usa el mismo mecanismo: lee el cuerpo JSON, lo valida con tu modelo y entrega la instancia a la función.

## Ejemplos

Dos rutas crean un modelo dentro del código, y la tercera recibe uno:

El ejemplo es el archivo `inventory-service/steps/m02/examples/pydantic_basics.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Pydantic basics")


class Product(BaseModel):
    sku: str
    name: str
    price_cents: int
    active: bool = True


@app.get("/from-python")
def from_python():
    product = Product(sku="CBL-001", name="USB-C cable 1 m", price_cents=1290)
    return {"type": type(product).__name__, "price": product.price_cents, "data": product.model_dump()}


@app.get("/from-json")
def from_json():
    text = '{"sku": "LMP-001", "name": "Desk lamp", "price_cents": "8990", "active": false}'
    return Product.model_validate_json(text)


@app.post("/products")
def create_product(product: Product):
    return product
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/basic.json`:

```json
{
  "sku": "CBL-002",
  "name": "HDMI cable 2 m",
  "price_cents": 2490
}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn pydantic_basics:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/from-python
curl http://127.0.0.1:8000/from-json
curl -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/basic.json"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"type":"Product","price":1290,"data":{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290,"active":true}}

200 application/json
{"sku":"LMP-001","name":"Desk lamp","price_cents":8990,"active":false}

200 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","price_cents":2490,"active":true}
```

En la segunda respuesta, el texto 8990 se convirtió en número: por defecto, Pydantic convierte cuando el significado es claro. El campo `active` aparece en todas las respuestas, porque tiene valor por defecto.

## Errores comunes

Cambiar un campo después y esperar validación: la asignación no se comprueba por defecto. Usar `dict(...)` o el antiguo método `.dict()` de la versión 1: usa `model_dump`. Olvidar la anotación de tipo, como en `quantity = 0`: Pydantic se niega a crear la clase.

## Seguridad

La conversión es práctica, pero puede ocultar errores del cliente. Para valores en los que texto y número no deben confundirse, Pydantic tiene un modo estricto, `Field(strict=True)`.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m02/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Comprueba que la aplicación responde:

```bash
curl http://127.0.0.1:8000/health
```

Después abre /docs, despliega POST /products y compara el schema con la clase `NewProduct`. ¿Qué campos son obligatorios? Añade `active: bool = True` a la clase, reinicia y mira otra vez.

## Resumen

Un modelo convierte datos externos en un objeto con tipos conocidos, o los rechaza.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Tipos de campo y restricciones](../field-types-and-constraints/README.es.md)
