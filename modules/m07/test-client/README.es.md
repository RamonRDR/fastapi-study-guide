# Probar con TestClient

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir pruebas de endpoint con TestClient que comprueban estado, headers y JSON

## Prerrequisitos

[Una estrategia de pruebas para APIs](../testing-strategy/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

`TestClient` llama a la aplicación dentro del mismo proceso. No hay puerto ni red, pero la solicitud pasa por el enrutamiento, la validación y la serialización reales. Usa la biblioteca httpx2.

Los métodos tienen los nombres de HTTP: `client.get`, `client.post`. `params` envía la query, `json` el cuerpo y `headers` los headers. La respuesta tiene `status_code`, `headers` y `json()`.

Comprueba las tres partes que importan: el estado, los headers que usan los clientes y el cuerpo. Compara el cuerpo completo cuando es pequeño, porque así también encuentras un campo que no debería estar.

## Ejemplos

Las pruebas de una aplicación que lee y crea productos:

El ejemplo es el archivo `inventory-service/steps/m07/examples/test_products.py`:

```python
from fastapi.testclient import TestClient
from products_app import app

client = TestClient(app)


def test_read_product():
    response = client.get("/products/CBL-001")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    assert response.json() == {"sku": "CBL-001", "name": "USB-C cable 1 m"}


def test_unknown_product():
    response = client.get("/products/XXX-999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found."}


def test_create_product():
    response = client.post("/products", json={"sku": "LMP-001", "name": "Desk lamp"})
    assert response.status_code == 201
    assert response.headers["location"] == "/products/LMP-001"
    assert client.get(response.headers["location"]).json()["name"] == "Desk lamp"


def test_invalid_sku_points_to_the_field():
    response = client.post("/products", json={"sku": "lamp", "name": "Desk lamp"})
    assert response.status_code == 422
    assert [error["loc"] for error in response.json()["detail"]] == [["body", "sku"]]
```

`inventory-service/steps/m07/examples/products_app.py`:

```python
from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

app = FastAPI(title="Products")
products = {"CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m"}}


class Product(BaseModel):
    sku: str = Field(pattern=r"^[A-Z]{3}-[0-9]{3}$")
    name: str = Field(min_length=1, max_length=80)


@app.get("/products/{sku}")
def read_product(sku: str) -> Product:
    if sku not in products:
        raise HTTPException(404, "Product not found.")
    return Product(**products[sku])


@app.post("/products", status_code=201)
def create_product(product: Product, response: Response) -> Product:
    if product.sku in products:
        raise HTTPException(409, "This SKU already exists.")
    products[product.sku] = product.model_dump()
    response.headers["Location"] = f"/products/{product.sku}"
    return product
```

Ejecuta las pruebas. No hace falta ningún servidor. La salida está debajo del comando; pytest también muestra el tiempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_products.py
```

```text
.... [100%]
4 passed
```

## Resultados esperados

Las cuatro pruebas cubren un éxito, un 404, una creación con su `Location` y un cuerpo inválido. La última comprueba dónde está el error, y no el texto del mensaje, que puede cambiar con una versión nueva de Pydantic.

## Errores comunes

Comprobar solo el estado: un cuerpo equivocado pasa. Una prueba que depende de que otra se haya ejecutado antes: cada una debe funcionar sola; la lección sobre bases de datos muestra cómo empezar limpio. Esperar una excepción en lugar de un 500: `TestClient` lanza las excepciones del servidor; `raise_server_exceptions=False` devuelve el 500.

## Seguridad

`TestClient` comprueba tu código, no la red: HTTPS, el proxy y CORS en un navegador quedan fuera. Nunca apuntes pruebas que escriben a una dirección real.

## Actividad guiada

Trabaja en la carpeta `inventory-service/steps/m07/start`. La aplicación está en `main.py` y tiene un error plantado; no lo corrijas antes de que una prueba lo encuentre. Escribe tus pruebas en `test_inventory.py`, que ya tiene la primera, y ejecútalas con este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Prueba GET /health y la validación de GET /products/{sku}. Un SKU con formato equivocado sin token responde 401, porque la identidad se comprueba primero; confírmalo. Ejecuta las pruebas, después cambia un valor esperado y lee cómo pytest muestra la diferencia.

## Resumen

TestClient envía solicitudes reales dentro del proceso; comprueba estado, headers y cuerpo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Una estrategia de pruebas para APIs](../testing-strategy/README.es.md) · [Siguiente: Sobrescritura de dependencias](../dependency-overrides/README.es.md)
