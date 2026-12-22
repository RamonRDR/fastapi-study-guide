# Transações, constraints e erros de integridade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Confirmar e desfazer transações e transformar erros de integridade em respostas 409

## Pré-requisitos

[Relacionamentos e estratégias de carregamento](../relationships/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma transação une várias mudanças: ou todas são salvas ou nenhuma é. `session.commit()` confirma e `session.rollback()` desfaz. `with session.begin()` faz isso por você: confirma no final e desfaz se uma exceção passar por ele.

Quando uma mudança quebra uma constraint, o SQLAlchemy lança `IntegrityError`. Para o cliente, isso costuma ser um 409: a requisição está bem formada, mas entra em conflito com os dados.

Deixe o banco decidir. Perguntar primeiro se o nome existe e inserir depois deixa um intervalo em que outra requisição pode inserir o mesmo nome.

## Exemplos

Criar um local e transferir unidades entre dois locais:

O exemplo é o arquivo `inventory-service/steps/m05/examples/transactions_and_integrity.py`:

```python
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query, Response
from pydantic import BaseModel, Field
from sqlalchemy import CheckConstraint, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Mapped, mapped_column

from database import Base, SessionDep, practice_tables


class Stock(Base):
    __tablename__ = "stock"
    __table_args__ = (CheckConstraint("quantity >= 0", name="ck_stock_quantity"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    place: Mapped[str] = mapped_column(unique=True)
    quantity: Mapped[int]


class NewStock(BaseModel):
    place: str = Field(min_length=1, max_length=40)
    quantity: int = Field(ge=0)


app = FastAPI(title="Transactions", lifespan=practice_tables(lambda: [
    Stock(place="north", quantity=30), Stock(place="south", quantity=5),
]))


@app.get("/stock")
def read_stock(session: SessionDep):
    return {row.place: row.quantity for row in session.scalars(select(Stock).order_by(Stock.id))}


@app.post("/stock", status_code=201)
def create_stock(data: NewStock, session: SessionDep):
    session.add(Stock(**data.model_dump()))
    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise HTTPException(409, "This place already exists.") from error
    return data


@app.post("/transfers", status_code=204)
def transfer(source: str, target: str, quantity: Annotated[int, Query(ge=1)], session: SessionDep):
    try:
        with session.begin():
            for place, change in ((target, quantity), (source, -quantity)):
                changed = session.execute(
                    update(Stock).where(Stock.place == place).values(quantity=Stock.quantity + change))
                if changed.rowcount == 0:
                    raise HTTPException(404, f"Unknown place: {place}.")
    except IntegrityError as error:
        raise HTTPException(409, "Not enough stock.") from error
    return Response(status_code=204)
```

O corpo da requisição está no arquivo `inventory-service/steps/m05/requests/place.json`:

```json
{
  "place": "north",
  "quantity": 8
}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn transactions_and_integrity:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i -X POST http://127.0.0.1:8000/stock -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/place.json"
curl -i -X POST "http://127.0.0.1:8000/transfers?source=north&target=south&quantity=10"
curl http://127.0.0.1:8000/stock
curl -i -X POST "http://127.0.0.1:8000/transfers?source=north&target=south&quantity=500"
curl -i -X POST "http://127.0.0.1:8000/transfers?source=west&target=south&quantity=1"
curl http://127.0.0.1:8000/stock
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
409 application/json
{"detail":"This place already exists."}

204

200 application/json
{"north":20,"south":15}

409 application/json
{"detail":"Not enough stock."}

404 application/json
{"detail":"Unknown place: west."}

200 application/json
{"north":20,"south":15}
```

A transferência de 500 já tinha somado unidades em south quando a conferência de north falhou. A transação desfez as duas mudanças, e o mesmo aconteceu no 404 do local desconhecido: a última leitura é igual à de antes dos dois erros.

## Erros comuns

Um `commit` depois de cada passo: um erro no meio deixa metade da operação salva. Usar a sessão depois de um `IntegrityError` sem `rollback`: ela se recusa a continuar. Ler a quantidade, subtrair no Python e salvar: duas requisições podem ler o mesmo valor, então deixe o UPDATE calcular, como em `Stock.quantity + change`.

## Segurança

A mensagem do `IntegrityError` contém o SQL e os valores. Registre-a no log do servidor se precisar e envie ao cliente um texto seu. Como outras constraints também podem falhar, escolha a mensagem só quando souber qual delas pode ser.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m05/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Crie POST /products/{sku}/movements, que muda a quantidade e salva o movimento em uma transação. Responda 409 para estoque insuficiente, para SKU repetido e para excluir um produto que tem movimentos.

## Resumo

Agrupe o que precisa acontecer junto, deixe as constraints decidirem e transforme `IntegrityError` em 409.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Relacionamentos e estratégias de carregamento](../relationships/README.pt-BR.md) · [Próxima: De objetos ORM a modelos de resposta](../orm-to-response-models/README.pt-BR.md)
