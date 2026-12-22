# Elegir códigos de estado

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Definir el código de estado de éxito de cada path operation y usar los helpers de estado

## Prerrequisitos

[Recibir un cuerpo de solicitud](../request-body-basics/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Sin instrucciones, FastAPI responde 200 cuando la función termina normalmente. El argumento `status_code` del decorador cambia ese estado de éxito, que también va a la documentación.

Elige el que describe lo que ocurrió. 200: aquí está la respuesta. 201: se creó algo. 202: la solicitud se aceptó y el trabajo no ha terminado. 204: funcionó y no hay cuerpo.

El módulo `fastapi.status` tiene nombres como `HTTP_201_CREATED`. Son los mismos números, pero el editor los completa y quien lee no necesita recordar el significado.

## Ejemplos

Una creación, una petición aceptada para después y una eliminación sin cuerpo:

El ejemplo es el archivo `inventory-service/steps/m01/examples/status_codes.py`:

```python
from fastapi import FastAPI, status

app = FastAPI(title="Status codes")
tasks = {1: "Count the cables"}


@app.get("/tasks")
def list_tasks():
    return tasks


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task():
    task_id = max(tasks, default=0) + 1
    tasks[task_id] = "New task"
    return {"id": task_id, "title": tasks[task_id]}


@app.post("/reports", status_code=status.HTTP_202_ACCEPTED)
def request_report():
    return {"message": "The report was requested."}


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    tasks.pop(task_id, None)
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn status_codes:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i -X POST http://127.0.0.1:8000/tasks
curl -i -X POST http://127.0.0.1:8000/reports
curl -i -X DELETE http://127.0.0.1:8000/tasks/1
curl http://127.0.0.1:8000/tasks
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
201 application/json
{"id":2,"title":"New task"}

202 application/json
{"message":"The report was requested."}

204 application/json

200 application/json
{"2":"New task"}
```

La respuesta de DELETE tiene el estado 204 y nada después de los headers. La lista final muestra que la tarea 1 ya no está y la tarea 2 sigue.

## Errores comunes

Responder 200 con un mensaje de error en el cuerpo: los clientes miran primero el estado. Devolver contenido con 204: ese estado no permite cuerpo. Poner `status_code` en la función en lugar del decorador: se convierte en un parámetro de query.

## Seguridad

Un 202 promete un trabajo que todavía no ocurrió. Responde así solo si el trabajo quedó registrado de verdad; si no, el cliente confía en algo que se perderá.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m01/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Haz que POST /products responda 201. Añade DELETE /products/{sku} con 204, que elimina el producto, y PUT /products/{sku}, que reemplaza sus datos con un cuerpo `ProductData` y responde 200.

## Resumen

El estado de éxito va en el decorador: 201 para creación, 202 para trabajo aceptado y 204 para respuesta sin cuerpo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Recibir un cuerpo de solicitud](../request-body-basics/README.es.md) · [Siguiente: Leer headers y cookies](../headers-and-cookies/README.es.md)
