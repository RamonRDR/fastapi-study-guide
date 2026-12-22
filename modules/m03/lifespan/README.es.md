# Lifespan: arranque y cierre

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Abrir y cerrar recursos compartidos con el context manager de lifespan

## Prerrequisitos

[Configuración y variables de entorno](../settings/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Algunos recursos se crean una vez y los usan todas las solicitudes: un conjunto de conexiones, un archivo cargado, un cliente de otra API. Crearlos en cada solicitud sería lento; crearlos al importar el archivo hace que las pruebas y las herramientas también lo paguen.

El `lifespan` es un context manager asíncrono. Lo que va antes de `yield` se ejecuta una vez, antes de la primera solicitud; lo que va después se ejecuta cuando el servidor se detiene.

`app.state` guarda lo que se creó. Las rutas llegan a él mediante `request.app.state`, preferiblemente dentro de una dependencia.

## Ejemplos

Los productos se cargan al iniciar y se liberan al cerrar:

El ejemplo es el archivo `inventory-service/steps/m03/examples/lifespan.py`:

```python
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("startup: loading products")
    app.state.products = {"CBL-001": 120}
    yield
    app.state.products.clear()
    print("shutdown: products released")


app = FastAPI(title="Lifespan", lifespan=lifespan)


@app.get("/products/{sku}")
def read_product(sku: str, request: Request):
    return {"sku": sku, "quantity": request.app.state.products.get(sku)}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn lifespan:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/products/CBL-001
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"sku":"CBL-001","quantity":120}
```

Detén el servidor con Ctrl+C y mira su terminal. Los dos mensajes del ejemplo rodean la vida del servidor:

```text
INFO:     Waiting for application startup.
startup: loading products
INFO:     Application startup complete.
...
INFO:     Waiting for application shutdown.
shutdown: products released
INFO:     Application shutdown complete.
```

## Errores comunes

Olvidar pasar `lifespan=lifespan` al crear la aplicación: no se ejecuta nada y `app.state.products` no existe. Crear una sesión o un usuario en el lifespan y compartirlo entre solicitudes: eso pertenece a una dependencia con `yield`. Mezclar el lifespan con las antiguas funciones `on_event`: usa solo el lifespan.

## Seguridad

Si el inicio falla, el servicio no arranca, y eso es bueno: es mejor que responder con la mitad de los recursos. No escribas direcciones de conexión con contraseñas en los mensajes de inicio.

## Actividad guiada

Trabaja en la carpeta `inventory-service/steps/m03/start/inventory`, que creaste en la actividad de la lección sobre routers. Ejecuta la aplicación con este comando y reiníciala después de cada cambio:

```bash
python -m uvicorn inventory.main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Crea una clase `ProductRepository`, que recibe los productos y guarda el diccionario. Constrúyela en el lifespan, guárdala en `app.state.repository` y escribe una dependencia `get_repository` que la devuelva.

## Resumen

Antes de `yield`, prepara lo que todos comparten; después, libera; todo lo que es de una sola solicitud queda en las dependencias.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Configuración y variables de entorno](../settings/README.es.md) · [Siguiente: Separar rutas, servicios y repositorios](../service-layer/README.es.md)
