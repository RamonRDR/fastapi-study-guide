# Tarefas em segundo plano

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar trabalhos curtos depois da resposta com BackgroundTasks e conhecer seus limites

## Pré-requisitos

[O event loop e chamadas bloqueantes](../event-loop-and-blocking/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Alguns trabalhos não precisam atrasar a resposta, como enviar uma mensagem. `BackgroundTasks` executa uma função depois que a resposta é enviada, no mesmo processo.

O status honesto é 202: a requisição foi aceita, mas o trabalho não terminou. Se o cliente precisa do resultado, dê a ele um lugar para consultar.

Os limites são importantes. Se o processo para, a tarefa se perde. Ninguém tenta de novo. A tarefa usa a mesma máquina das requisições. Serve para trabalho curto cuja perda é aceitável; o resto precisa de uma fila, assunto da última lição.

## Exemplos

O exemplo confirma um pedido. O pedido 13 simula uma falha do serviço de mensagens:

O exemplo é o arquivo `inventory-service/steps/m08/examples/background.py`:

```python
import logging
from typing import Annotated

from fastapi import BackgroundTasks, FastAPI, HTTPException, Path

app = FastAPI(title="Background tasks")
logger = logging.getLogger("uvicorn.error")
messages: dict[int, str] = {}


async def send_message(order_id: int):
    # A fictional sender. It writes the result, because nobody waits for it.
    try:
        if order_id == 13:
            raise ConnectionError("The message service refused the connection.")
        messages[order_id] = "sent"
    except ConnectionError:
        logger.exception("message for order %d failed", order_id)
        messages[order_id] = "failed"


@app.post("/orders/{order_id}/confirmation", status_code=202)
def confirm(order_id: Annotated[int, Path(ge=1, le=100)], tasks: BackgroundTasks):
    messages[order_id] = "pending"
    tasks.add_task(send_message, order_id)
    return {"order_id": order_id, "message": messages[order_id]}


@app.get("/orders/{order_id}/confirmation")
def read_confirmation(order_id: int):
    if order_id not in messages:
        raise HTTPException(404, "There is no message for this order.")
    return {"order_id": order_id, "message": messages[order_id]}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn background:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i -X POST http://127.0.0.1:8000/orders/7/confirmation
curl http://127.0.0.1:8000/orders/7/confirmation
curl -X POST http://127.0.0.1:8000/orders/13/confirmation
curl http://127.0.0.1:8000/orders/13/confirmation
curl -i http://127.0.0.1:8000/orders/8/confirmation
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
202 application/json
{"order_id":7,"message":"pending"}

200 application/json
{"order_id":7,"message":"sent"}

202 application/json
{"order_id":13,"message":"pending"}

200 application/json
{"order_id":13,"message":"failed"}

404 application/json
{"detail":"There is no message for this order."}
```

A primeira resposta disse `pending`, e a requisição seguinte já encontrou `sent`. No pedido 13, o cliente recebeu o mesmo 202, e só a segunda requisição e o log do servidor mostram a falha.

## Erros comuns

Levantar `HTTPException` na tarefa: a resposta já foi enviada. Deixar a exceção escapar: o cliente não fica sabendo; registre a falha. Usar a sessão da requisição: abra uma nova dentro da tarefa. Usar `async def` com uma chamada que bloqueia: a regra da lição anterior também vale aqui.

## Segurança

Não prometa na resposta algo que pode não acontecer. Para dinheiro, pedidos e obrigações legais, salve o trabalho no banco antes de responder.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m08/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

POST /products/{sku}/alerts demora um segundo, porque espera o serviço de mensagens. Mova o envio para uma tarefa em segundo plano, responda 202 e registre `failed` quando o envio falhar. Meça o tempo da resposta antes e depois.

## Resumo

Trabalho curto depois da resposta, com 202, registro da falha e sem garantias.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O event loop e chamadas bloqueantes](../event-loop-and-blocking/README.pt-BR.md) · [Próxima: Streaming e respostas grandes](../streaming-responses/README.pt-BR.md)
