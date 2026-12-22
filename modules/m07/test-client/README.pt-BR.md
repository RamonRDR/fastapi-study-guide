# Testando com TestClient

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever testes de endpoint com TestClient que conferem status, headers e JSON

## Pré-requisitos

[Uma estratégia de testes para APIs](../testing-strategy/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

`TestClient` chama a aplicação dentro do mesmo processo. Não há porta nem rede, mas a requisição passa pelo roteamento, pela validação e pela serialização reais. Ele usa a biblioteca httpx2.

Os métodos têm os nomes do HTTP: `client.get`, `client.post`. `params` envia a query, `json` o corpo e `headers` os headers. A resposta tem `status_code`, `headers` e `json()`.

Confira as três partes que importam: o status, os headers que os clientes usam e o corpo. Compare o corpo completo quando ele é pequeno, porque isso também encontra um campo que não deveria estar lá.

## Exemplos

Os testes de uma aplicação que lê e cria produtos:

O exemplo é o arquivo `inventory-service/steps/m07/examples/test_products.py`:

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

Execute os testes. Nenhum servidor é necessário. A saída está abaixo do comando; o pytest também mostra o tempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_products.py
```

```text
.... [100%]
4 passed
```

## Resultados esperados

Os quatro testes cobrem um sucesso, um 404, uma criação com o seu `Location` e um corpo inválido. O último confere onde está o erro, e não o texto da mensagem, que pode mudar com uma versão nova do Pydantic.

## Erros comuns

Conferir só o status: um corpo errado passa. Um teste que depende de outro ter rodado antes: cada um deve funcionar sozinho; a lição sobre bancos mostra como começar limpo. Esperar uma exceção no lugar de um 500: o `TestClient` levanta as exceções do servidor; `raise_server_exceptions=False` retorna o 500.

## Segurança

O `TestClient` confere o seu código, não a rede: HTTPS, proxy e CORS em um navegador ficam de fora. Nunca aponte testes que escrevem para um endereço real.

## Atividade guiada

Trabalhe na pasta `inventory-service/steps/m07/start`. A aplicação está em `main.py` e tem um erro plantado; não o corrija antes que um teste o encontre. Escreva os seus testes em `test_inventory.py`, que já tem o primeiro, e execute-os com este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Teste GET /health e a validação de GET /products/{sku}. Um SKU no formato errado sem token responde 401, porque a identidade é conferida primeiro; confirme. Execute os testes, depois mude um valor esperado e leia como o pytest mostra a diferença.

## Resumo

O TestClient envia requisições reais dentro do processo; confira status, headers e corpo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Uma estratégia de testes para APIs](../testing-strategy/README.pt-BR.md) · [Próxima: Sobrescrita de dependências](../dependency-overrides/README.pt-BR.md)
