# CRUD com select, insert, update e delete

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Implementar criação, leitura, atualização e exclusão com statements do SQLAlchemy 2.x

## Pré-requisitos

[Uma sessão por requisição](../session-per-request/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

O SQLAlchemy tem uma função para cada comando SQL: `select`, `insert`, `update` e `delete`. Você monta o statement, e a sessão o executa.

`session.execute` retorna linhas; `session.scalars` retorna os objetos da primeira coluna; `session.scalar` retorna um único valor. `returning` traz de volta o que o banco gerou, como o novo `id`.

Nas escritas, `rowcount` diz quantas linhas mudaram. Zero significa que nada tinha aquele identificador, então a resposta é 404. Termine toda escrita com `commit`.

## Exemplos

As quatro operações em uma tabela:

O exemplo é o arquivo `inventory-service/steps/m05/examples/crud_statements.py`:

```python
from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field
from sqlalchemy import delete, insert, select, update
from sqlalchemy.orm import Mapped, mapped_column

from database import Base, SessionDep, practice_tables


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    quantity: Mapped[int]


class ProductData(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    quantity: int = Field(ge=0)


app = FastAPI(title="CRUD", lifespan=practice_tables(lambda: [Product(name="USB-C cable 1 m", quantity=120)]))


@app.get("/products")
def list_products(session: SessionDep):
    rows = session.execute(select(Product.id, Product.name, Product.quantity).order_by(Product.id))
    return [dict(row) for row in rows.mappings()]


@app.post("/products", status_code=201)
def create_product(data: ProductData, session: SessionDep):
    product_id = session.scalar(insert(Product).values(**data.model_dump()).returning(Product.id))
    session.commit()
    return {"id": product_id, **data.model_dump()}


@app.put("/products/{product_id}")
def replace_product(product_id: int, data: ProductData, session: SessionDep):
    result = session.execute(update(Product).where(Product.id == product_id).values(**data.model_dump()))
    if result.rowcount == 0:
        raise HTTPException(404, "Product not found.")
    session.commit()
    return {"id": product_id, **data.model_dump()}


@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int, session: SessionDep):
    result = session.execute(delete(Product).where(Product.id == product_id))
    if result.rowcount == 0:
        raise HTTPException(404, "Product not found.")
    session.commit()
    return Response(status_code=204)
```

O corpo da requisição está no arquivo `inventory-service/steps/m05/requests/product.json`:

```json
{
  "name": "HDMI cable 2 m",
  "quantity": 40
}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn crud_statements:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/products
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/product.json"
curl -X PUT http://127.0.0.1:8000/products/1 -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/product.json"
curl -i -X DELETE http://127.0.0.1:8000/products/2
curl -i -X DELETE http://127.0.0.1:8000/products/2
curl http://127.0.0.1:8000/products
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
[{"id":1,"name":"USB-C cable 1 m","quantity":120}]

201 application/json
{"id":2,"name":"HDMI cable 2 m","quantity":40}

200 application/json
{"id":1,"name":"HDMI cable 2 m","quantity":40}

204

404 application/json
{"detail":"Product not found."}

200 application/json
[{"id":1,"name":"HDMI cable 2 m","quantity":40}]
```

O novo produto recebeu do banco o `id` 2. O segundo DELETE não mudou nenhuma linha e recebeu 404. A lista final mostra o produto substituído.

## Erros comuns

Um `update` ou `delete` sem `where`: ele atinge a tabela inteira. Ler uma linha antes só para saber se ela existe: `rowcount` responde com um único comando. Uma lista sem `order_by`: o banco não promete nenhuma ordem.

## Segurança

O SQLAlchemy envia os valores de `where` e `values` como parâmetros, então eles não ficam abertos a injection. O perigo volta se você colocar texto do cliente dentro de `text(...)`.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m05/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Passe GET /products e POST /products para o banco e adicione DELETE /products/{sku}, que responde 204 ou 404. Crie um produto, pare o servidor, inicie-o de novo e confirme que o produto continua lá.

## Resumo

Monte o statement, execute-o na sessão, olhe o `rowcount` e confirme com `commit`.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Uma sessão por requisição](../session-per-request/README.pt-BR.md) · [Próxima: Relacionamentos e estratégias de carregamento](../relationships/README.pt-BR.md)
