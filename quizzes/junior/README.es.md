# Quiz Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comprobar conocimientos de FastAPI de nivel Junior con 12 preguntas deterministas

## Cómo responder

Cada pregunta tiene una respuesta correcta. En cada bloque de código, `app` es una aplicación FastAPI, y los imports se omitieron. Escribe una letra para cada pregunta, de la 1 a la 12, y compruébalas en la raíz del repositorio. El programa solo compara letras: usa la biblioteca estándar y no guarda nada. Las explicaciones están al final de la página.

Escribe tus 12 letras en el lugar del ejemplo:

```bash
python -m scripts.quiz junior ABCDABCDABCD
```

## Pregunta 1

¿Qué responde esta aplicación a `GET /shelves/abc`?

```python
@app.get("/shelves/{number}")
def read_shelf(number: int):
    return {"number": number}
```

- **A.** 200
- **B.** 400
- **C.** 404
- **D.** 422

## Pregunta 2

En esta ruta, ¿qué es `limit`?

```python
@app.get("/products")
def list_products(limit: int = 20):
    return limit
```

- **A.** Un query parameter opcional
- **B.** Un query parameter obligatorio
- **C.** Un campo del cuerpo JSON
- **D.** Un path parameter

## Pregunta 3

¿Qué devuelve `GET /products/latest`?

```python
@app.get("/products/{sku}")
def read_product(sku: str):
    return "one: " + sku


@app.get("/products/latest")
def read_latest():
    return "latest"
```

- **A.** "latest"
- **B.** "one: latest"
- **C.** 404
- **D.** 405

## Pregunta 4

¿Dónde busca FastAPI `product` en esta ruta?

```python
class Product(BaseModel):
    sku: str


@app.post("/products")
def create_product(product: Product):
    return product
```

- **A.** En la query string
- **B.** En un formulario
- **C.** En el cuerpo JSON
- **D.** En los headers

## Pregunta 5

¿Qué estado envía esta ruta cuando crea el producto?

```python
@app.post("/products")
def create_product():
    return {"sku": "CBL-001"}
```

- **A.** 200
- **B.** 201
- **C.** 202
- **D.** 204

## Pregunta 6

El cliente envía `{"quantity": 0}`. ¿Qué ocurre?

```python
calls = []


class Movement(BaseModel):
    quantity: int = Field(ge=1)


@app.post("/movements")
def create_movement(movement: Movement):
    calls.append(movement)
    return movement
```

- **A.** La función se ejecuta y recibe 0
- **B.** La función se ejecuta y recibe 1
- **C.** La respuesta es 500
- **D.** La respuesta es 422 y la función no se ejecuta

## Pregunta 7

¿Qué recibe el cliente?

```python
class ProductOut(BaseModel):
    sku: str


class ProductWithCost(ProductOut):
    cost_cents: int


@app.get("/product")
def read_product() -> ProductOut:
    return ProductWithCost(sku="CBL-001", cost_cents=700)
```

- **A.** `{"sku": "CBL-001", "cost_cents": 700}`
- **B.** `{"sku": "CBL-001"}`
- **C.** `{"cost_cents": 700}`
- **D.** Un error 500

## Pregunta 8

El cliente envía `{"name": "Lamp"}`. ¿Cuál es el valor de `sent`?

```python
class Changes(BaseModel):
    name: str | None = None
    note: str | None = None


changes = Changes.model_validate({"name": "Lamp"})
sent = changes.model_dump(exclude_unset=True)
```

- **A.** `{"name": "Lamp", "note": None}`
- **B.** `{"note": None}`
- **C.** `{"name": "Lamp"}`
- **D.** `{}`

## Pregunta 9

¿Cuál es el cuerpo de la respuesta a `GET /products/1`?

```python
@app.get("/products/{sku}")
def read_product(sku: str):
    raise HTTPException(404, "Product not found.")
```

- **A.** `"Product not found."`
- **B.** `{"error": "Product not found."}`
- **C.** `{"message": "Product not found."}`
- **D.** `{"detail": "Product not found."}`

## Pregunta 10

¿Qué dirección tiene el documento JSON que `/docs` lee de forma predeterminada?

- **A.** `/openapi.json`
- **B.** `/docs.json`
- **C.** `/redoc`
- **D.** `/schema`

## Pregunta 11

`get_page` es una función. ¿Qué forma la declara como dependencia?

- **A.** `Depends(get_page())`
- **B.** `Depends(get_page)`
- **C.** `Depends("get_page")`
- **D.** `get_page(Depends)`

## Pregunta 12

¿Qué header lee esta ruta?

```python
@app.get("/echo")
def echo(x_request_id: Annotated[str | None, Header()] = None):
    return x_request_id
```

- **A.** `x_request_id`
- **B.** `XRequestId`
- **C.** `X-Request-ID`
- **D.** `Request-ID`

## Respuestas

**1. D** · La dirección coincide con la ruta, pero "abc" no es un entero. La conversión falla, y la función no se llama.

Dificultad: Fundamental · Lección: [Parámetros de path y conversión de tipos](../../modules/m01/path-parameters/README.es.md)

**2. A** · Un tipo simple que no está en la ruta viene de la query string. El valor predeterminado lo hace opcional.

Dificultad: Fundamental · Lección: [Parámetros de query, valores por defecto y opcionales](../../modules/m01/query-parameters/README.es.md)

**3. B** · Responde la primera ruta que coincide. Declara la dirección fija antes de la que tiene un parámetro.

Dificultad: Intermedia · Lección: [Orden de rutas, conflictos y semántica de los métodos](../../modules/m01/route-order-and-methods/README.es.md)

**4. C** · Un parámetro cuyo tipo es un modelo de Pydantic viene del cuerpo JSON.

Dificultad: Fundamental · Lección: [Recibir un cuerpo de solicitud](../../modules/m01/request-body-basics/README.es.md)

**5. A** · El valor predeterminado es 200 para todos los métodos. Para una creación, escribe `status_code=201` en el decorador.

Dificultad: Fundamental · Lección: [Elegir códigos de estado](../../modules/m01/status-codes/README.es.md)

**6. D** · El cuerpo se valida antes de la función. Un valor inválido se rechaza, nunca se corrige.

Dificultad: Fundamental · Lección: [Tipos de campo y restricciones](../../modules/m02/field-types-and-constraints/README.es.md)

**7. B** · `ProductWithCost` hereda de `ProductOut`. El tipo de retorno filtra la respuesta, así que el campo extra se queda en el servidor.

Dificultad: Intermedia · Lección: [Filtrar la salida con response_model](../../modules/m02/response-model/README.es.md)

**8. C** · `exclude_unset` conserva solo los campos que envió el cliente. Así PATCH deja los demás sin cambios.

Dificultad: Intermedia · Lección: [Actualizaciones parciales con PATCH](../../modules/m02/partial-updates/README.es.md)

**9. D** · FastAPI pone el texto en el campo `detail`, con el estado 404.

Dificultad: Fundamental · Lección: [Lanzar HTTPException](../../modules/m04/http-exception/README.es.md)

**10. A** · La página de `/docs` se genera a partir del documento OpenAPI. ReDoc y otras herramientas pueden leer el mismo documento.

Dificultad: Fundamental · Lección: [Documentación interactiva: Swagger UI y ReDoc](../../modules/m00/interactive-docs/README.es.md)

**11. B** · Pasa la función, sin llamarla. FastAPI la llama en cada solicitud y lee sus parámetros.

Dificultad: Fundamental · Lección: [Inyección de dependencias con Depends](../../modules/m03/dependency-injection/README.es.md)

**12. C** · Los guiones bajos se convierten en guiones, y los nombres de headers no distinguen mayúsculas de minúsculas.

Dificultad: Fundamental · Lección: [Leer headers y cookies](../../modules/m01/headers-and-cookies/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Siguiente: Quiz Mid-level](../mid/README.es.md)
