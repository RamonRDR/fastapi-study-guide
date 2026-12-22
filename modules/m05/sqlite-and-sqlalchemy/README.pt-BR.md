# SQLite e SQLAlchemy 2.x

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conectar a um banco SQLite local por meio de uma engine do SQLAlchemy 2.x

## Pré-requisitos

[Respostas vazias e condicionais](../../m04/conditional-responses/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Até aqui os dados sumiam quando o servidor parava. Um banco de dados os guarda. O SQLite é um banco completo em um único arquivo, vem com o Python e não precisa de servidor, o que é ideal para estudar.

O SQLAlchemy é a biblioteca que conversa com o banco. Seu ponto de partida é a engine: ela conhece o endereço e mantém um conjunto de conexões. O endereço `sqlite:///practice.db` significa um arquivo na pasta em que você executa o servidor. O arquivo só é aberto no primeiro uso.

`engine.begin()` abre uma transação e a salva no final; `engine.connect()` basta para ler. Em `text`, os valores entram por nomes com dois-pontos, como `:minimum`.

## Exemplos

O exemplo cria uma tabela na inicialização, coloca duas linhas nela e as lê com SQL:

O exemplo é o arquivo `inventory-service/steps/m05/examples/sqlite_and_sqlalchemy.py`:

```python
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import create_engine, text

DATABASE_URL = os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///practice.db")
engine = create_engine(DATABASE_URL)


@asynccontextmanager
async def lifespan(app: FastAPI):
    with engine.begin() as connection:
        connection.execute(text("DROP TABLE IF EXISTS stock"))
        connection.execute(text("CREATE TABLE stock (sku TEXT PRIMARY KEY, quantity INTEGER NOT NULL)"))
        connection.execute(
            text("INSERT INTO stock (sku, quantity) VALUES (:sku, :quantity)"),
            [{"sku": "CBL-001", "quantity": 120}, {"sku": "LMP-001", "quantity": 15}],
        )
    yield
    engine.dispose()


app = FastAPI(title="SQLite and SQLAlchemy", lifespan=lifespan)


@app.get("/database")
def read_database():
    with engine.connect() as connection:
        total = connection.scalar(text("SELECT count(*) FROM stock"))
    return {"dialect": engine.dialect.name, "driver": engine.dialect.driver, "rows": total}


@app.get("/stock")
def read_stock(minimum: int = 0):
    query = text("SELECT sku, quantity FROM stock WHERE quantity >= :minimum ORDER BY sku")
    with engine.connect() as connection:
        rows = connection.execute(query, {"minimum": minimum}).mappings().all()
    return [dict(row) for row in rows]
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn sqlite_and_sqlalchemy:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/database
curl http://127.0.0.1:8000/stock
curl "http://127.0.0.1:8000/stock?minimum=100"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"dialect":"sqlite","driver":"pysqlite","rows":2}

200 application/json
[{"sku":"CBL-001","quantity":120},{"sku":"LMP-001","quantity":15}]

200 application/json
[{"sku":"CBL-001","quantity":120}]
```

As duas linhas vieram do arquivo. Cada início deste exemplo apaga e cria a tabela de novo, para você ver sempre o mesmo resultado. O arquivo `practice.db` fica na pasta do repositório, e o Git o ignora.

## Erros comuns

Uma f-string para montar SQL: use parâmetros. Uma mudança que some: ela foi feita com `connect()` sem um commit. Um banco novo e vazio que ninguém esperava: o endereço é relativo, então o servidor foi iniciado em outra pasta. Database is locked: outro programa está escrevendo no mesmo arquivo.

## Segurança

Parâmetros são a proteção contra SQL injection: o valor viaja separado e nunca vira SQL. A variável `PRACTICE_DATABASE_URL` pode mudar o endereço, mas estes exemplos apagam suas tabelas, então nunca a aponte para dados que você quer manter.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m05/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Confira se a aplicação responde:

```bash
curl http://127.0.0.1:8000/health
```

Crie `database.py` com uma engine cujo endereço vem de `INVENTORY_DATABASE_URL` e, por padrão, é `sqlite:///inventory.db`. Adicione uma rota GET /database que executa `SELECT 1` e retorna o resultado.

## Resumo

A engine conhece o endereço e mantém as conexões, e os valores sempre viajam como parâmetros.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Modelos ORM declarativos](../orm-models/README.pt-BR.md)
