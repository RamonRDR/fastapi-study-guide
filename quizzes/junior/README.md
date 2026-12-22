# Junior Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check Junior-level FastAPI knowledge with 12 deterministic questions

## How to answer

Each question has one right answer. In every code block, `app` is a FastAPI application and the imports were left out. Write one letter for each question, from 1 to 12, and check them in the root of the repository. The program only compares letters: it uses the standard library and saves nothing. The explanations are at the end of the page.

Type your 12 letters in the place of the example:

```bash
python -m scripts.quiz junior ABCDABCDABCD
```

## Question 1

What does this application answer to `GET /shelves/abc`?

```python
@app.get("/shelves/{number}")
def read_shelf(number: int):
    return {"number": number}
```

- **A.** 200
- **B.** 400
- **C.** 404
- **D.** 422

## Question 2

In this route, what is `limit`?

```python
@app.get("/products")
def list_products(limit: int = 20):
    return limit
```

- **A.** An optional query parameter
- **B.** A required query parameter
- **C.** A field of the JSON body
- **D.** A path parameter

## Question 3

What does `GET /products/latest` return?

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

## Question 4

Where does FastAPI look for `product` in this route?

```python
class Product(BaseModel):
    sku: str


@app.post("/products")
def create_product(product: Product):
    return product
```

- **A.** In the query string
- **B.** In a form
- **C.** In the JSON body
- **D.** In the headers

## Question 5

Which status does this route send when it creates the product?

```python
@app.post("/products")
def create_product():
    return {"sku": "CBL-001"}
```

- **A.** 200
- **B.** 201
- **C.** 202
- **D.** 204

## Question 6

The client sends `{"quantity": 0}`. What happens?

```python
calls = []


class Movement(BaseModel):
    quantity: int = Field(ge=1)


@app.post("/movements")
def create_movement(movement: Movement):
    calls.append(movement)
    return movement
```

- **A.** The function runs and receives 0
- **B.** The function runs and receives 1
- **C.** The answer is 500
- **D.** The answer is 422 and the function does not run

## Question 7

What does the client receive?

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
- **D.** An error 500

## Question 8

The client sends `{"name": "Lamp"}`. What is the value of `sent`?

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

## Question 9

What is the body of the answer to `GET /products/1`?

```python
@app.get("/products/{sku}")
def read_product(sku: str):
    raise HTTPException(404, "Product not found.")
```

- **A.** `"Product not found."`
- **B.** `{"error": "Product not found."}`
- **C.** `{"message": "Product not found."}`
- **D.** `{"detail": "Product not found."}`

## Question 10

Which address has the JSON document that `/docs` reads by default?

- **A.** `/openapi.json`
- **B.** `/docs.json`
- **C.** `/redoc`
- **D.** `/schema`

## Question 11

`get_page` is a function. Which form declares it as a dependency?

- **A.** `Depends(get_page())`
- **B.** `Depends(get_page)`
- **C.** `Depends("get_page")`
- **D.** `get_page(Depends)`

## Question 12

Which header does this route read?

```python
@app.get("/echo")
def echo(x_request_id: Annotated[str | None, Header()] = None):
    return x_request_id
```

- **A.** `x_request_id`
- **B.** `XRequestId`
- **C.** `X-Request-ID`
- **D.** `Request-ID`

## Answers

**1. D** · The address matches the route, but "abc" is not an integer. The conversion fails, and the function is not called.

Difficulty: Foundational · Lesson: [Path Parameters and Type Conversion](../../modules/m01/path-parameters/README.md)

**2. A** · A simple type that is not in the path comes from the query string. The default value makes it optional.

Difficulty: Foundational · Lesson: [Query Parameters, Defaults and Optional Values](../../modules/m01/query-parameters/README.md)

**3. B** · The first route that matches answers. Declare the fixed address before the one with a parameter.

Difficulty: Intermediate · Lesson: [Route Order, Conflicts and Method Semantics](../../modules/m01/route-order-and-methods/README.md)

**4. C** · A parameter whose type is a Pydantic model comes from the JSON body.

Difficulty: Foundational · Lesson: [Receiving a Request Body](../../modules/m01/request-body-basics/README.md)

**5. A** · The default is 200 for every method. For a creation, write `status_code=201` in the decorator.

Difficulty: Foundational · Lesson: [Choosing Status Codes](../../modules/m01/status-codes/README.md)

**6. D** · The body is validated before the function. An invalid value is refused, never corrected.

Difficulty: Foundational · Lesson: [Field Types and Constraints](../../modules/m02/field-types-and-constraints/README.md)

**7. B** · `ProductWithCost` inherits from `ProductOut`. The return type filters the answer, so the extra field stays on the server.

Difficulty: Intermediate · Lesson: [Filtering Output with response_model](../../modules/m02/response-model/README.md)

**8. C** · `exclude_unset` keeps only the fields that the client sent. That is how PATCH leaves the others unchanged.

Difficulty: Intermediate · Lesson: [Partial Updates with PATCH](../../modules/m02/partial-updates/README.md)

**9. D** · FastAPI puts the text in the field `detail`, with the status 404.

Difficulty: Foundational · Lesson: [Raising HTTPException](../../modules/m04/http-exception/README.md)

**10. A** · The page of `/docs` is generated from the OpenAPI document. ReDoc and other tools can read the same document.

Difficulty: Foundational · Lesson: [Interactive Docs: Swagger UI and ReDoc](../../modules/m00/interactive-docs/README.md)

**11. B** · Pass the function, without calling it. FastAPI calls it in each request and reads its parameters.

Difficulty: Foundational · Lesson: [Dependency Injection with Depends](../../modules/m03/dependency-injection/README.md)

**12. C** · The underscores become hyphens, and header names do not distinguish uppercase from lowercase.

Difficulty: Foundational · Lesson: [Reading Headers and Cookies](../../modules/m01/headers-and-cookies/README.md)

## Navigation

[Guide](../../README.md) · [Next: Mid-level Quiz](../mid/README.md)
