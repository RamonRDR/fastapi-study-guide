# Relacionamentos e estratégias de carregamento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Modelar relacionamentos um-para-muitos e evitar consultas N+1 com estratégias de carregamento

## Pré-requisitos

[CRUD com select, insert, update e delete](../crud-statements/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma categoria tem muitos produtos. No banco, o produto guarda o `category_id`, uma chave estrangeira. No Python, `relationship` oferece `category.products` e `product.category`, e `back_populates` mantém os dois lados de acordo.

Por padrão, os objetos relacionados só são carregados quando você os toca. É prático, mas em uma lista isso significa uma consulta para a lista e mais uma para cada item: o problema N+1.

`selectinload` pede todos os objetos relacionados em uma única segunda consulta. Para um lado muitos-para-um, como `product.category`, `joinedload` traz tudo em uma consulta com JOIN.

## Exemplos

A mesma lista com as duas formas de carregamento e um contador de consultas na sessão:

O exemplo é o arquivo `inventory-service/steps/m05/examples/relationships.py`:

```python
from typing import Literal

from fastapi import FastAPI
from sqlalchemy import ForeignKey, event, select
from sqlalchemy.orm import Mapped, Session, mapped_column, relationship, selectinload

from database import Base, SessionDep, practice_tables


class Category(Base):
    __tablename__ = "category"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    products: Mapped[list["Product"]] = relationship(back_populates="category", order_by="Product.id")


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    category_id: Mapped[int] = mapped_column(ForeignKey("category.id"), index=True)
    category: Mapped[Category] = relationship(back_populates="products")


app = FastAPI(title="Relationships", lifespan=practice_tables(lambda: [
    Category(name="cables", products=[Product(name="USB-C cable 1 m"), Product(name="HDMI cable 2 m")]),
    Category(name="lighting", products=[Product(name="Desk lamp")]),
    Category(name="tools", products=[]),
]))


@event.listens_for(Session, "do_orm_execute")
def count_queries(state):
    state.session.info["queries"] = state.session.info.get("queries", 0) + 1


@app.get("/categories")
def list_categories(session: SessionDep, loading: Literal["lazy", "selectin"] = "lazy"):
    query = select(Category).order_by(Category.id)
    if loading == "selectin":
        query = query.options(selectinload(Category.products))
    categories = {c.name: [p.name for p in c.products] for c in session.scalars(query)}
    return {"queries": session.info["queries"], "categories": categories}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn relationships:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/categories
curl "http://127.0.0.1:8000/categories?loading=selectin"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"queries":4,"categories":{"cables":["USB-C cable 1 m","HDMI cable 2 m"],"lighting":["Desk lamp"],"tools":[]}}

200 application/json
{"queries":2,"categories":{"cables":["USB-C cable 1 m","HDMI cable 2 m"],"lighting":["Desk lamp"],"tools":[]}}
```

O conteúdo é o mesmo, mas foram 4 consultas contra 2. Com 100 categorias seriam 101 contra 2.

## Erros comuns

Não perceber o N+1 porque a tabela de prática é pequena: conte as consultas, como aqui, ou ligue `create_engine(..., echo=True)`. Carregar tudo sempre: carregue só o que a resposta usa. Usar um relacionamento depois que a sessão foi fechada: o SQLAlchemy lança DetachedInstanceError.

## Segurança

Uma lista que carrega seus relacionamentos sem limite pode trazer metade do banco. Mantenha a paginação mesmo com uma estratégia de carregamento eficiente.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m05/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Crie o modelo `Movement`, com `product_id` como chave estrangeira indexada e `change`, e ligue-o a `Product`. Faça GET /products/{sku} incluir os movimentos, carregados com `selectinload`. Ao reiniciar, `create_all` cria a tabela que falta.

## Resumo

A chave estrangeira guarda a ligação, `relationship` navega por ela, e a estratégia de carregamento decide quantas consultas são feitas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: CRUD com select, insert, update e delete](../crud-statements/README.pt-BR.md) · [Próxima: Transações, constraints e erros de integridade](../transactions-and-integrity/README.pt-BR.md)
