# Validar parámetros con Path y Query

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Añadir restricciones, alias y descripciones a parámetros con Path y Query

## Prerrequisitos

[Parámetros de query, valores por defecto y opcionales](../query-parameters/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Un tipo dice que el valor es un número; no dice qué números tienen sentido. `Path` y `Query` añaden reglas: `ge` y `le` para límites, `min_length` y `max_length` para textos y `pattern` para una expresión regular.

Las reglas van dentro de `Annotated`, junto al tipo, y el valor por defecto queda fuera, después del signo igual. El argumento sigue siendo un argumento común de Python.

`alias` cambia el nombre público, lo que ayuda cuando el nombre no es válido en Python, como max-price. `description` va a la documentación. Un tipo lista con `Query()` acepta el mismo parámetro varias veces.

## Ejemplos

Un formato de código en el path, un número con límites, un alias y un parámetro repetido:

El ejemplo es el archivo `inventory-service/steps/m01/examples/parameter_validation.py`:

```python
from typing import Annotated

from fastapi import FastAPI, Path, Query

app = FastAPI(title="Parameter validation")


@app.get("/products/{sku}")
def read_product(
    sku: Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$", description="Three letters, a hyphen and three digits.")],
):
    return {"sku": sku}


@app.get("/products")
def list_products(
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
    max_price: Annotated[int | None, Query(alias="max-price", ge=0, description="Price in cents.")] = None,
    tag: Annotated[list[str] | None, Query()] = None,
):
    return {"limit": limit, "maxPrice": max_price, "tags": tag or []}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn parameter_validation:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/products/CBL-001
curl -i http://127.0.0.1:8000/products/cbl-1
curl "http://127.0.0.1:8000/products?limit=5&max-price=2000&tag=new&tag=usb"
curl -i "http://127.0.0.1:8000/products?limit=500"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"sku":"CBL-001"}

422 application/json
{"detail":[{"type":"string_pattern_mismatch","loc":["path","sku"],"msg":"String should match pattern '^[A-Z]{3}-[0-9]{3}$'","input":"cbl-1","ctx":{"pattern":"^[A-Z]{3}-[0-9]{3}$"}}]}

200 application/json
{"limit":5,"maxPrice":2000,"tags":["new","usb"]}

422 application/json
{"detail":[{"type":"less_than_equal","loc":["query","limit"],"msg":"Input should be less than or equal to 50","input":"500","ctx":{"le":50}}]}
```

El SKU inválido y el límite de 500 se rechazaron antes de ejecutar la función. El error trae en `ctx` la regla que falló. El parámetro `tag`, enviado dos veces, llegó como lista.

## Errores comunes

Olvidar `Query()` en un tipo lista: FastAPI espera un cuerpo de solicitud en lugar de la query. Escribir el valor por defecto dentro de `Query` al usar `Annotated`: FastAPI se niega a iniciar. Un pattern sin las marcas de inicio y fin: se aceptan textos más largos que contienen el formato.

## Seguridad

Limita siempre cuántos elementos puede pedir un cliente: sin un máximo, una solicitud puede pedirlo todo. Validar el formato no dice que el cliente pueda ver el producto; eso es autorización, tema de otro módulo.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m01/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Limita `limit` a valores de 1 a 50 y aplica el pattern del SKU en GET /products/{sku}. Como otras rutas lo usarán, crea un alias, `Sku = Annotated[str, Path(...)]`, y úsalo como tipo del argumento.

## Resumen

Pon las reglas en `Annotated` con `Path` o `Query`, y los valores inválidos nunca llegan a tu función.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Parámetros de query, valores por defecto y opcionales](../query-parameters/README.es.md) · [Siguiente: Recibir un cuerpo de solicitud](../request-body-basics/README.es.md)
