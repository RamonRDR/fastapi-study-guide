# Fundamentos de seguridad para APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar las principales amenazas a las APIs y los controles que aplica este módulo

## Prerrequisitos

[Evolucionar datos con seguridad](../../m05/data-evolution/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Tres preguntas protegen una API. ¿Quién llama? Eso es autenticación. ¿Puede esa persona hacer esto? Eso es autorización. ¿Qué sale en la respuesta? Solo lo que el cliente necesita.

Los fallos más comunes en las APIs son simples. Un endpoint devuelve el objeto de otra persona porque comprueba solo el id. La respuesta lleva campos internos. Una ruta que cambia datos quedó abierta. Un inicio de sesión acepta intentos sin límite.

Cada control de este módulo responde a uno de ellos: hash de contraseñas, tokens, usuario actual, scopes, API keys, headers de seguridad, CORS y límites de tasa. HTTPS protege el camino entre cliente y servidor y, en producción, es obligatorio.

## Ejemplos

El ejemplo tiene el mismo pedido en dos rutas. La primera tiene los fallos; la segunda los corrige:

El ejemplo es el archivo `inventory-service/steps/m06/examples/security_fundamentals.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Security fundamentals")
orders = {
    1: {"id": 1, "owner": "ana", "item": "USB-C cable", "supplier_cost_cents": 610},
    2: {"id": 2, "owner": "bruno", "item": "Desk lamp", "supplier_cost_cents": 4100},
}


class OrderOut(BaseModel):
    id: int
    item: str


def caller(x_demo_user: Annotated[str, Header()]) -> str:
    # Anyone can write this header. The next lessons replace it with a real identity.
    return x_demo_user


@app.get("/unsafe/orders/{order_id}")
def read_any_order(order_id: int):
    return orders[order_id] if order_id in orders else {}


@app.get("/orders/{order_id}")
def read_own_order(order_id: int, user: Annotated[str, Depends(caller)]) -> OrderOut:
    order = orders.get(order_id)
    if order is None or order["owner"] != user:
        raise HTTPException(404, "Order not found.")
    return OrderOut(**order)
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn security_fundamentals:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/unsafe/orders/2
curl -H "X-Demo-User: ana" http://127.0.0.1:8000/orders/1
curl -i -H "X-Demo-User: ana" http://127.0.0.1:8000/orders/2
curl -i http://127.0.0.1:8000/orders/1
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"id":2,"owner":"bruno","item":"Desk lamp","supplier_cost_cents":4100}

200 application/json
{"id":1,"item":"USB-C cable"}

404 application/json
{"detail":"Order not found."}

422 application/json
{"detail":[{"type":"missing","loc":["header","x-demo-user"],"msg":"Field required","input":null}]}
```

La ruta insegura entregó el pedido de Bruno a cualquiera y mostró el costo del proveedor. La otra compara el dueño, responde 404 para el pedido de otra persona y devuelve solo los campos de `OrderOut`. Sin el header, la validación rechaza la solicitud.

## Errores comunes

Comprobar solo si el usuario inició sesión: el dueño del objeto también importa. Ocultar el botón en la página y dejar la ruta abierta: el cliente no es una protección. Devolver 403 para el objeto de otra persona cuando su existencia es secreta: 404 dice menos.

## Seguridad

`X-Demo-User` no es autenticación, porque cualquiera escribe cualquier nombre en él. Está aquí solo para mostrar la autorización por dueño. Prueba estos fallos solo en tu propia aplicación o con permiso.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m06/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Comprueba que la aplicación responde y observa lo que revela la segunda respuesta:

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/products
```

Escribe una lista con todas las rutas del archivo y, para cada una, quién puede llamarla: cualquiera, una persona que lee, una persona que cambia, o una máquina. Esa lista guía las próximas actividades.

## Resumen

Autentica, autoriza cada objeto y devuelve solo lo necesario.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Hash de contraseñas](../password-hashing/README.es.md)
