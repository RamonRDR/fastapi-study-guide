# Inyección de dependencias con Depends

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Declarar dependencias con Depends y explicar cómo FastAPI las resuelve en cada solicitud

## Prerrequisitos

[Actualizaciones parciales con PATCH](../../m02/partial-updates/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una dependencia es una función que prepara algo que la ruta necesita: opciones, una conexión, el usuario actual. La ruta la declara con `Depends`, y FastAPI la llama.

En cada solicitud, FastAPI mira los argumentos de la dependencia como si fueran de la ruta, lee y valida los valores, llama a la función y entrega el resultado. Después ejecuta la ruta.

La ventaja es que la regla queda en un solo lugar. La ruta dice qué necesita, no cómo construirlo, y en las pruebas puedes cambiar la dependencia por otra.

## Ejemplos

Dos rutas comparten las mismas opciones de paginación:

El ejemplo es el archivo `inventory-service/steps/m03/examples/dependency_injection.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, Query

app = FastAPI(title="Dependency injection")


def page_options(limit: Annotated[int, Query(ge=1, le=50)] = 10, offset: Annotated[int, Query(ge=0)] = 0):
    return {"limit": limit, "offset": offset}


@app.get("/products")
def list_products(page: Annotated[dict, Depends(page_options)]):
    return {"resource": "products", "page": page}


@app.get("/orders")
def list_orders(page: Annotated[dict, Depends(page_options)]):
    return {"resource": "orders", "page": page}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn dependency_injection:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/products
curl "http://127.0.0.1:8000/orders?limit=5&offset=20"
curl -i "http://127.0.0.1:8000/orders?limit=0"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"resource":"products","page":{"limit":10,"offset":0}}

200 application/json
{"resource":"orders","page":{"limit":5,"offset":20}}

422 application/json
{"detail":[{"type":"greater_than_equal","loc":["query","limit"],"msg":"Input should be greater than or equal to 1","input":"0","ctx":{"ge":1}}]}
```

Los límites valen para las dos rutas, y el error apunta a `limit` en la query, como si el parámetro fuera de la propia ruta. En /docs, las dos operaciones muestran los dos parámetros.

## Errores comunes

Escribir `Depends(page_options())`, con paréntesis: eso llama a la función al cargar el archivo, así que pasa solo el nombre. Llamar a la dependencia a mano dentro de la ruta: se pierde la validación. Usar `Depends` para un cálculo simple que no depende de la solicitud: basta una función común.

## Seguridad

Las comprobaciones de acceso son buenas dependencias, porque una regla compartida es difícil de olvidar a medias. Pero una dependencia protege solo las rutas que la declaran.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m03/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Comprueba que la aplicación responde:

```bash
curl http://127.0.0.1:8000/health
```

Mueve `limit` y `offset` de GET /products a una función `page_options` y recibe el resultado con `Depends`. El comportamiento debe seguir igual, incluido el 422 para `limit=0`.

## Resumen

Declara con `Depends` lo que la ruta necesita, y FastAPI lo resuelve en cada solicitud, con validación y documentación.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Dependencias de clase y dependencias con yield](../class-and-yield-dependencies/README.es.md)
