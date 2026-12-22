# Headers de respuesta y Location

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Definir headers de respuesta, incluido Location para recursos creados

## Prerrequisitos

[Clases de respuesta y media types](../response-classes/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Los headers dicen cosas sobre la respuesta: dónde está el nuevo recurso, cuánto tiempo puede guardarse, qué cookie conservar. Declara un argumento de tipo `Response` y cambia sus headers; FastAPI los une a la respuesta normal.

Después de una creación, el 201 suele venir con `Location`, la dirección del nuevo recurso. `app.url_path_for` la construye a partir del nombre de la función de la ruta, así que la dirección sigue cualquier cambio en el path.

`Cache-Control` dice a navegadores y proxies si pueden reutilizar la respuesta. `set_cookie` escribe el header Set-Cookie con sus opciones de protección.

## Ejemplos

Caché, la dirección de un producto creado y una cookie:

El ejemplo es el archivo `inventory-service/steps/m04/examples/response_headers.py`:

```python
from fastapi import FastAPI, HTTPException, Response, status

app = FastAPI(title="Response headers")
products = {1: "USB-C cable 1 m"}


@app.get("/products/{product_id}")
def read_product(product_id: int, response: Response):
    if product_id not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.")
    response.headers["Cache-Control"] = "private, max-age=60"
    return {"id": product_id, "name": products[product_id]}


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(name: str, response: Response):
    product_id = max(products) + 1
    products[product_id] = name
    response.headers["Location"] = app.url_path_for("read_product", product_id=product_id)
    return {"id": product_id, "name": name}


@app.get("/theme")
def choose_theme(response: Response):
    response.set_cookie("theme", "dark", max_age=3600, httponly=True, samesite="lax")
    return {"theme": "dark"}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn response_headers:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i http://127.0.0.1:8000/products/1
curl -i -X POST "http://127.0.0.1:8000/products?name=HDMI%20cable"
curl http://127.0.0.1:8000/products/2
curl -i http://127.0.0.1:8000/theme
curl -i http://127.0.0.1:8000/products/9
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
cache-control: private, max-age=60
{"id":1,"name":"USB-C cable 1 m"}

201 application/json
location: /products/2
{"id":2,"name":"HDMI cable"}

200 application/json
{"id":2,"name":"HDMI cable"}

200 application/json
set-cookie: theme=dark; HttpOnly; Max-Age=3600; Path=/; SameSite=lax
{"theme":"dark"}

404 application/json
{"detail":"Product not found."}
```

El valor en `location` funciona: la siguiente solicitud lo usó y encontró el producto. La cookie vino con HttpOnly, una validez de una hora y SameSite. Un producto desconocido recibe 404.

## Errores comunes

Cambiar el argumento `Response` y devolver otro objeto de respuesta: los headers del primero se pierden, así que defínelos en el que devuelves. Escribir la dirección a mano: queda mal cuando cambia un prefijo. Guardar en caché datos privados con public: un proxy compartido podría entregarlos a otra persona.

## Seguridad

Las cookies de sesión necesitan `httponly`, `samesite` y, fuera de tu computadora, `secure=True`. Para respuestas con datos personales, usa `Cache-Control: no-store`.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m04/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Haz que POST /products responda con `Location`, construido con `app.url_path_for("read_product", sku=product.sku)`. Pide la dirección recibida y confirma que responde 200.

## Resumen

Usa el argumento `Response` para headers, `url_path_for` para direcciones y las opciones de protección en las cookies.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Clases de respuesta y media types](../response-classes/README.es.md) · [Siguiente: Paginación, filtros y ordenación](../pagination/README.es.md)
