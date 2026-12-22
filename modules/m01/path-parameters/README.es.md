# Parámetros de path y conversión de tipos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Declarar parámetros de path tipados y observar la conversión y la validación automáticas

## Prerrequisitos

[Path operations y métodos HTTP](../path-operations/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Un parámetro de path es una parte variable del path, escrita entre llaves. La función lo recibe en un argumento con el mismo nombre.

La anotación de tipo decide qué ocurre con el texto de la URL. Con `int`, FastAPI lo convierte en número antes de llamar a tu función. Si la conversión es imposible, la función no se ejecuta y el cliente recibe 422 con el motivo.

Un `Enum` limita el parámetro a una lista de valores, que también aparecen en la documentación. El conversor `:path` acepta barras, para valores como un nombre de archivo con carpetas.

## Ejemplos

Las tres rutas muestran un número, una lista fija de opciones y un valor con barras.

El ejemplo es el archivo `inventory-service/steps/m01/examples/path_parameters.py`:

```python
from enum import Enum

from fastapi import FastAPI

app = FastAPI(title="Path parameters")


class Category(str, Enum):
    cables = "cables"
    lighting = "lighting"


@app.get("/products/{product_id}")
def read_product(product_id: int):
    return {"productId": product_id, "next": product_id + 1}


@app.get("/categories/{category}")
def read_category(category: Category):
    return {"category": category, "isLighting": category is Category.lighting}


@app.get("/files/{file_path:path}")
def read_file_name(file_path: str):
    return {"filePath": file_path}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn path_parameters:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/products/7
curl -i http://127.0.0.1:8000/products/abc
curl http://127.0.0.1:8000/categories/lighting
curl -i http://127.0.0.1:8000/categories/food
curl http://127.0.0.1:8000/files/manuals/lamp.pdf
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"productId":7,"next":8}

422 application/json
{"detail":[{"type":"int_parsing","loc":["path","product_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"abc"}]}

200 application/json
{"category":"lighting","isLighting":true}

422 application/json
{"detail":[{"type":"enum","loc":["path","category"],"msg":"Input should be 'cables' or 'lighting'","input":"food","ctx":{"expected":"'cables' or 'lighting'"}}]}

200 application/json
{"filePath":"manuals/lamp.pdf"}
```

El valor 7 llegó como entero, porque el código pudo sumarle 1. En las respuestas 422, `loc` dice dónde está el problema, `msg` lo explica e `input` repite lo que se envió.

## Errores comunes

Nombres distintos en el path y en la función: FastAPI trata el argumento como parámetro de query, y el valor del path se pierde. Falta la anotación de tipo: el valor sigue siendo texto y sumar 1 falla. Esperar 404 para abc: el path coincidió, y lo inválido era el valor.

## Seguridad

Un valor con barras puede contener partes como dos puntos seguidos. Este ejemplo solo devuelve el texto; nunca abras un archivo con una ruta que vino del cliente sin comprobarla.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m01/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Añade GET /products/{sku}, con `sku: str`, que devuelve `products[sku]`. Pide CBL-001. Después pide ZZZ-999, lee el KeyError en la terminal del servidor y piensa qué estado debería haber recibido el cliente. Lo corregirás en este mismo módulo.

## Resumen

Llaves en el path, el mismo nombre en la función y una anotación de tipo: FastAPI convierte el valor o responde 422.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Path operations y métodos HTTP](../path-operations/README.es.md) · [Siguiente: Parámetros de query, valores por defecto y opcionales](../query-parameters/README.es.md)
