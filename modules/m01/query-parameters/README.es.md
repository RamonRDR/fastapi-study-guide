# Parámetros de query, valores por defecto y opcionales

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Declarar parámetros de query obligatorios, opcionales y con valor por defecto

## Prerrequisitos

[Parámetros de path y conversión de tipos](../path-parameters/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Los parámetros de query van después del signo de interrogación en la URL, como pares nombre=valor unidos por el signo et. Normalmente filtran, ordenan o limitan un resultado.

Un argumento de la función que no está en el path se convierte en parámetro de query. Sin valor por defecto es obligatorio. Con valor por defecto es opcional, y la función recibe ese valor cuando el cliente no envía nada.

El tipo `bool | None` con el valor por defecto None permite distinguir tres casos: verdadero, falso y no informado. Para booleanos, FastAPI acepta textos como true, yes, on y 1.

## Ejemplos

Una ruta con un parámetro obligatorio, uno con valor por defecto y uno opcional:

El ejemplo es el archivo `inventory-service/steps/m01/examples/query_parameters.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="Query parameters")


@app.get("/products")
def list_products(category: str, limit: int = 10, in_stock: bool | None = None):
    return {"category": category, "limit": limit, "inStock": in_stock}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn query_parameters:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl "http://127.0.0.1:8000/products?category=cables"
curl "http://127.0.0.1:8000/products?category=cables&limit=5&in_stock=yes"
curl -i http://127.0.0.1:8000/products
curl -i "http://127.0.0.1:8000/products?category=cables&limit=five"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"category":"cables","limit":10,"inStock":null}

200 application/json
{"category":"cables","limit":5,"inStock":true}

422 application/json
{"detail":[{"type":"missing","loc":["query","category"],"msg":"Field required","input":null}]}

422 application/json
{"detail":[{"type":"int_parsing","loc":["query","limit"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"five"}]}
```

En la primera respuesta, `limit` tiene su valor por defecto e `inStock` es null, porque no se envió nada. En la segunda, el texto yes se convirtió en true. Un parámetro obligatorio ausente y un número inválido dan 422, con valores distintos en `type`.

## Errores comunes

URL sin comillas en la terminal: el shell interpreta el signo et y corta el comando. Escribir `limit: int | None` sin valor por defecto: el parámetro acepta null, pero sigue siendo obligatorio. Tratar None como falso: comprueba cuál de los tres casos recibiste.

## Seguridad

La URL completa suele acabar en los logs y en el historial del navegador. No envíes contraseñas, tokens ni datos personales en la query.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m01/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Haz que GET /products acepte una `category` opcional y un `limit` con el valor por defecto 10. Filtra la lista por categoría solo cuando se informe y devuelve como máximo `limit` elementos.

## Resumen

Los argumentos fuera del path son parámetros de query, y el valor por defecto decide si son obligatorios.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Parámetros de path y conversión de tipos](../path-parameters/README.es.md) · [Siguiente: Validar parámetros con Path y Query](../parameter-validation/README.es.md)
