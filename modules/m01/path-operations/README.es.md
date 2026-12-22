# Path operations y métodos HTTP

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Declarar path operations GET, POST, PUT, PATCH y DELETE con decoradores

## Prerrequisitos

[Llamar a tu API con curl y Python](../../m00/calling-your-api/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una path operation es la combinación de un path con un método HTTP. FastAPI tiene un decorador para cada método: `@app.get`, `@app.post`, `@app.put`, `@app.patch` y `@app.delete`.

Cada método lleva una intención. GET lee. POST crea algo o inicia una acción. PUT reemplaza el recurso completo. PATCH cambia una parte. DELETE elimina. El framework no lo impone: es tu código quien debe cumplir la promesa.

El mismo path puede tener varias operaciones, una por método, cada una con su función. El nombre de la función es libre, pero uno claro ayuda, porque aparece en la documentación.

## Ejemplos

Esta aplicación guarda un contador de inventario en memoria. Todavía no necesita datos de la solicitud, así que puedes fijarte solo en los métodos.

El ejemplo es el archivo `inventory-service/steps/m01/examples/path_operations.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="Stock counter")
counter = {"value": 0, "reviewed": False}


@app.get("/counter")
def read_counter():
    return counter


@app.post("/counter/entries")
def add_entry():
    counter["value"] += 1
    return counter


@app.put("/counter")
def replace_counter():
    counter.update({"value": 100, "reviewed": False})
    return counter


@app.patch("/counter")
def mark_reviewed():
    counter["reviewed"] = True
    return counter


@app.delete("/counter")
def reset_counter():
    counter.update({"value": 0, "reviewed": False})
    return counter
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn path_operations:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/counter
curl -X POST http://127.0.0.1:8000/counter/entries
curl -X PUT http://127.0.0.1:8000/counter
curl -X PATCH http://127.0.0.1:8000/counter
curl -X DELETE http://127.0.0.1:8000/counter
curl -i -X DELETE http://127.0.0.1:8000/counter/entries
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"value":0,"reviewed":false}

200 application/json
{"value":1,"reviewed":false}

200 application/json
{"value":100,"reviewed":false}

200 application/json
{"value":100,"reviewed":true}

200 application/json
{"value":0,"reviewed":false}

405 application/json
{"detail":"Method Not Allowed"}
```

PUT escribe el contador completo, por eso `reviewed` vuelve a false; PATCH cambia solo `reviewed` y conserva el valor. La última solicitud usa un path que existe con un método que nadie declaró, y la respuesta es 405.

## Errores comunes

Usar GET para cambiar datos: los navegadores y las cachés pueden repetir un GET sin preguntar. Dos funciones con el mismo método y path: solo responde la primera. Olvidar la barra al inicio del path: el servidor inicia, pero la ruta nunca responde y recibes 404.

## Seguridad

El estado en una variable de Python se pierde cuando el servidor se detiene y no se comparte entre varios procesos del servidor. Para practicar está bien; la persistencia llega en otro módulo.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m01/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Primero, comprueba que responde `{"status":"ok"}`:

```bash
curl http://127.0.0.1:8000/health
```

Después añade GET /products, que devuelve la lista de valores del diccionario `products`, y pruébalo con curl y en /docs.

## Resumen

Un decorador por método y path; el método le dice al cliente qué esperar, y tu código debe respetarlo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Parámetros de path y conversión de tipos](../path-parameters/README.es.md)
