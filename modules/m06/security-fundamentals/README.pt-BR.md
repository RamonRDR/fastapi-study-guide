# Fundamentos de segurança para APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar as principais ameaças a APIs e os controles que este módulo aplica

## Pré-requisitos

[Evoluindo dados com segurança](../../m05/data-evolution/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Três perguntas protegem uma API. Quem está chamando? Isso é autenticação. Essa pessoa pode fazer isso? Isso é autorização. O que sai na resposta? Só o que o cliente precisa.

As falhas mais comuns em APIs são simples. Um endpoint devolve o objeto de outra pessoa porque confere só o id. A resposta leva campos internos. Uma rota que muda dados ficou aberta. Um login aceita tentativas sem limite.

Cada controle deste módulo responde a uma delas: hash de senhas, tokens, usuário atual, scopes, API keys, headers de segurança, CORS e limites de taxa. O HTTPS protege o caminho entre cliente e servidor e, em produção, é obrigatório.

## Exemplos

O exemplo tem o mesmo pedido em duas rotas. A primeira tem as falhas; a segunda as corrige:

O exemplo é o arquivo `inventory-service/steps/m06/examples/security_fundamentals.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Security fundamentals")
orders = {
    1: {"id": 1, "owner": "ana", "item": "USB-C cable", "supplier_cost_cents": 610},
    2: {"id": 2, "owner": "bruno", "item": "Desk lamp", "supplier_cost_cents": 4100},
}


class OrderOut(BaseModel):
    id: int
    item: str


def caller(x_demo_user: Annotated[str, Header()]) -> str:
    # Anyone can write this header. The next lessons replace it with a real identity.
    return x_demo_user


@app.get("/unsafe/orders/{order_id}")
def read_any_order(order_id: int):
    return orders[order_id] if order_id in orders else {}


@app.get("/orders/{order_id}")
def read_own_order(order_id: int, user: Annotated[str, Depends(caller)]) -> OrderOut:
    order = orders.get(order_id)
    if order is None or order["owner"] != user:
        raise HTTPException(404, "Order not found.")
    return OrderOut(**order)
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn security_fundamentals:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/unsafe/orders/2
curl -H "X-Demo-User: ana" http://127.0.0.1:8000/orders/1
curl -i -H "X-Demo-User: ana" http://127.0.0.1:8000/orders/2
curl -i http://127.0.0.1:8000/orders/1
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"id":2,"owner":"bruno","item":"Desk lamp","supplier_cost_cents":4100}

200 application/json
{"id":1,"item":"USB-C cable"}

404 application/json
{"detail":"Order not found."}

422 application/json
{"detail":[{"type":"missing","loc":["header","x-demo-user"],"msg":"Field required","input":null}]}
```

A rota insegura entregou o pedido do Bruno a qualquer um e mostrou o custo do fornecedor. A outra compara o dono, responde 404 para o pedido de outra pessoa e retorna só os campos de `OrderOut`. Sem o header, a validação recusa a requisição.

## Erros comuns

Conferir só se o usuário está logado: o dono do objeto também importa. Esconder o botão na página e deixar a rota aberta: o cliente não é uma proteção. Retornar 403 para o objeto de outra pessoa quando a existência dele é segredo: 404 diz menos.

## Segurança

`X-Demo-User` não é autenticação, porque qualquer um escreve qualquer nome nele. Está aqui só para mostrar a autorização por dono. Teste essas falhas só na sua própria aplicação ou com permissão.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m06/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Confira se a aplicação responde e observe o que a segunda resposta revela:

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/products
```

Escreva uma lista com todas as rotas do arquivo e, para cada uma, quem pode chamá-la: qualquer um, uma pessoa que lê, uma pessoa que muda, ou uma máquina. Essa lista guia as próximas atividades.

## Resumo

Autentique, autorize cada objeto e retorne só o necessário.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Hash de senhas](../password-hashing/README.pt-BR.md)
