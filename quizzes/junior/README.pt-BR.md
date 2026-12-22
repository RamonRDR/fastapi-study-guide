# Quiz Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conferir conhecimentos de FastAPI de nível Junior com 12 questões determinísticas

## Como responder

Cada questão tem uma resposta certa. Em todo bloco de código, `app` é uma aplicação FastAPI, e os imports ficaram de fora. Escreva uma letra para cada questão, da 1 à 12, e confira-as na raiz do repositório. O programa só compara letras: ele usa a biblioteca padrão e não salva nada. As explicações ficam no fim da página.

Digite as suas 12 letras no lugar do exemplo:

```bash
python -m scripts.quiz junior ABCDABCDABCD
```

## Questão 1

O que esta aplicação responde a `GET /shelves/abc`?

```python
@app.get("/shelves/{number}")
def read_shelf(number: int):
    return {"number": number}
```

- **A.** 200
- **B.** 400
- **C.** 404
- **D.** 422

## Questão 2

Nesta rota, o que é `limit`?

```python
@app.get("/products")
def list_products(limit: int = 20):
    return limit
```

- **A.** Um query parameter opcional
- **B.** Um query parameter obrigatório
- **C.** Um campo do corpo JSON
- **D.** Um path parameter

## Questão 3

O que `GET /products/latest` devolve?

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

## Questão 4

Onde o FastAPI procura `product` nesta rota?

```python
class Product(BaseModel):
    sku: str


@app.post("/products")
def create_product(product: Product):
    return product
```

- **A.** Na query string
- **B.** Em um formulário
- **C.** No corpo JSON
- **D.** Nos headers

## Questão 5

Qual status esta rota envia quando cria o produto?

```python
@app.post("/products")
def create_product():
    return {"sku": "CBL-001"}
```

- **A.** 200
- **B.** 201
- **C.** 202
- **D.** 204

## Questão 6

O cliente envia `{"quantity": 0}`. O que acontece?

```python
calls = []


class Movement(BaseModel):
    quantity: int = Field(ge=1)


@app.post("/movements")
def create_movement(movement: Movement):
    calls.append(movement)
    return movement
```

- **A.** A função roda e recebe 0
- **B.** A função roda e recebe 1
- **C.** A resposta é 500
- **D.** A resposta é 422 e a função não roda

## Questão 7

O que o cliente recebe?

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
- **D.** Um erro 500

## Questão 8

O cliente envia `{"name": "Lamp"}`. Qual é o valor de `sent`?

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

## Questão 9

Qual é o corpo da resposta a `GET /products/1`?

```python
@app.get("/products/{sku}")
def read_product(sku: str):
    raise HTTPException(404, "Product not found.")
```

- **A.** `"Product not found."`
- **B.** `{"error": "Product not found."}`
- **C.** `{"message": "Product not found."}`
- **D.** `{"detail": "Product not found."}`

## Questão 10

Qual endereço tem o documento JSON que o `/docs` lê por padrão?

- **A.** `/openapi.json`
- **B.** `/docs.json`
- **C.** `/redoc`
- **D.** `/schema`

## Questão 11

`get_page` é uma função. Qual forma a declara como dependência?

- **A.** `Depends(get_page())`
- **B.** `Depends(get_page)`
- **C.** `Depends("get_page")`
- **D.** `get_page(Depends)`

## Questão 12

Qual header esta rota lê?

```python
@app.get("/echo")
def echo(x_request_id: Annotated[str | None, Header()] = None):
    return x_request_id
```

- **A.** `x_request_id`
- **B.** `XRequestId`
- **C.** `X-Request-ID`
- **D.** `Request-ID`

## Respostas

**1. D** · O endereço combina com a rota, mas "abc" não é um inteiro. A conversão falha, e a função não é chamada.

Dificuldade: Fundamental · Lição: [Parâmetros de path e conversão de tipos](../../modules/m01/path-parameters/README.pt-BR.md)

**2. A** · Um tipo simples que não está no caminho vem da query string. O valor padrão o torna opcional.

Dificuldade: Fundamental · Lição: [Parâmetros de query, valores padrão e opcionais](../../modules/m01/query-parameters/README.pt-BR.md)

**3. B** · Responde a primeira rota que combina. Declare o endereço fixo antes daquele com um parâmetro.

Dificuldade: Intermediária · Lição: [Ordem de rotas, conflitos e semântica dos métodos](../../modules/m01/route-order-and-methods/README.pt-BR.md)

**4. C** · Um parâmetro cujo tipo é um modelo do Pydantic vem do corpo JSON.

Dificuldade: Fundamental · Lição: [Recebendo um corpo de requisição](../../modules/m01/request-body-basics/README.pt-BR.md)

**5. A** · O padrão é 200 para todos os métodos. Para uma criação, escreva `status_code=201` no decorator.

Dificuldade: Fundamental · Lição: [Escolhendo status codes](../../modules/m01/status-codes/README.pt-BR.md)

**6. D** · O corpo é validado antes da função. Um valor inválido é recusado, nunca corrigido.

Dificuldade: Fundamental · Lição: [Tipos de campo e restrições](../../modules/m02/field-types-and-constraints/README.pt-BR.md)

**7. B** · `ProductWithCost` herda de `ProductOut`. O tipo de retorno filtra a resposta, então o campo a mais fica no servidor.

Dificuldade: Intermediária · Lição: [Filtrando a saída com response_model](../../modules/m02/response-model/README.pt-BR.md)

**8. C** · `exclude_unset` mantém só os campos que o cliente enviou. É assim que o PATCH deixa os outros sem mudança.

Dificuldade: Intermediária · Lição: [Atualizações parciais com PATCH](../../modules/m02/partial-updates/README.pt-BR.md)

**9. D** · O FastAPI coloca o texto no campo `detail`, com o status 404.

Dificuldade: Fundamental · Lição: [Lançando HTTPException](../../modules/m04/http-exception/README.pt-BR.md)

**10. A** · A página do `/docs` é gerada do documento OpenAPI. O ReDoc e outras ferramentas podem ler o mesmo documento.

Dificuldade: Fundamental · Lição: [Documentação interativa: Swagger UI e ReDoc](../../modules/m00/interactive-docs/README.pt-BR.md)

**11. B** · Passe a função, sem chamá-la. O FastAPI a chama em cada requisição e lê os parâmetros dela.

Dificuldade: Fundamental · Lição: [Injeção de dependências com Depends](../../modules/m03/dependency-injection/README.pt-BR.md)

**12. C** · Os sublinhados viram hífens, e nomes de headers não diferenciam maiúsculas de minúsculas.

Dificuldade: Fundamental · Lição: [Lendo headers e cookies](../../modules/m01/headers-and-cookies/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Próxima: Quiz Mid-level](../mid/README.pt-BR.md)
