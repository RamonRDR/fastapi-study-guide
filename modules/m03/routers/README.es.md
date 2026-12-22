# Organizar con APIRouter

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Dividir el servicio en routers con prefijos, tags y dependencias compartidas

## Prerrequisitos

[Subdependencias, caché y alias con Annotated](../sub-dependencies/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Cuando el archivo crece, agrupa las rutas por tema. Un `APIRouter` funciona como la aplicación, pero no hace nada solo: la aplicación lo incluye con `include_router`.

El router guarda lo que comparten sus rutas: `prefix` para el inicio del path, `tags` para la agrupación en la documentación y `dependencies` para comprobaciones cuyo resultado ninguna ruta necesita recibir.

`include_router` puede añadir otro prefijo. En el ejemplo, las rutas de almacenes están en /admin, y su archivo no lo sabe.

## Ejemplos

Una aplicación en tres archivos, dentro de la carpeta `routers_app`:

El ejemplo es el archivo `inventory-service/steps/m03/examples/routers_app/main.py`:

```python
from fastapi import FastAPI

from routers_app import products, warehouses

app = FastAPI(title="Routers")
app.include_router(products.router)
app.include_router(warehouses.router, prefix="/admin")
```

`inventory-service/steps/m03/examples/routers_app/products.py`:

```python
from fastapi import APIRouter

router = APIRouter(prefix="/products", tags=["products"])


@router.get("")
def list_products():
    return ["CBL-001", "LMP-001"]


@router.get("/{sku}")
def read_product(sku: str):
    return {"sku": sku}
```

`inventory-service/steps/m03/examples/routers_app/warehouses.py`:

```python
from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException


def require_practice_header(x_practice: Annotated[str | None, Header()] = None):
    if x_practice != "yes":
        raise HTTPException(400, "Send the X-Practice header with the value yes.")


router = APIRouter(prefix="/warehouses", tags=["warehouses"], dependencies=[Depends(require_practice_header)])


@router.get("")
def list_warehouses():
    return [{"id": 1, "city": "Recife"}]
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn routers_app.main:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/products
curl http://127.0.0.1:8000/products/CBL-001
curl -i http://127.0.0.1:8000/admin/warehouses
curl http://127.0.0.1:8000/admin/warehouses -H "X-Practice: yes"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
["CBL-001","LMP-001"]

200 application/json
{"sku":"CBL-001"}

400 application/json
{"detail":"Send the X-Practice header with the value yes."}

200 application/json
[{"id":1,"city":"Recife"}]
```

Los productos quedaron en el path de su router. Los almacenes recibieron los dos prefijos, y la comprobación en `dependencies` rechazó la solicitud sin el header antes de ejecutar la ruta.

## Errores comunes

Ruta no encontrada después de la división: el router no se incluyó, o el prefijo se repitió en el decorador. Un path que termina con barra en un lugar y sin barra en otro: FastAPI redirige, lo que confunde a los clientes, así que elige una forma. Un import circular: un router no debe importar el archivo que crea la aplicación.

## Seguridad

Una dependencia en el router protege todas sus rutas, incluidas las futuras. Es más seguro que recordar la comprobación en cada función. El header de este ejemplo es solo para practicar y no es autenticación.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m03/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

En la carpeta start, crea una carpeta `inventory`, con `main.py` y `products.py`. Mueve las rutas de productos a un `APIRouter` e inclúyelo. A partir de aquí, ejecuta `inventory.main:app` en lugar de `main:app` en el comando.

## Resumen

Un router por tema, con su prefijo, tags y dependencias, y una aplicación que solo une las partes.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Subdependencias, caché y alias con Annotated](../sub-dependencies/README.es.md) · [Siguiente: Configuración y variables de entorno](../settings/README.es.md)
