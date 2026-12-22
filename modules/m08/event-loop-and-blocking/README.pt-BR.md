# O event loop e chamadas bloqueantes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Detectar chamadas bloqueantes e movê-las para um pool de threads

## Pré-requisitos

[Path operations síncronas ou assíncronas](../sync-vs-async/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma chamada é bloqueante quando espera sem devolver o controle. No event loop, isso para o processo inteiro: nenhuma outra requisição avança, e nem `/health` responde.

Há três correções. Mudar a rota para `def`, e o FastAPI usa uma thread. Manter `async def` e passar a função para `run_in_threadpool`. Ou usar uma biblioteca com `await`.

Threads resolvem espera, não cálculo pesado, porque o Python normalmente executa um cálculo por vez em cada processo. Cálculos longos pertencem a outro processo.

## Exemplos

O exemplo inicia uma pequena tarefa que bate a cada 10 ms enquanto o trabalho de 300 ms acontece. Se as batidas param, o loop foi bloqueado:

O exemplo é o arquivo `inventory-service/steps/m08/examples/blocking.py`:

```python
import asyncio
import time
from contextlib import suppress
from enum import Enum

from fastapi import FastAPI
from fastapi.concurrency import run_in_threadpool

app = FastAPI(title="Blocking calls")


class Mode(str, Enum):
    blocking = "blocking"
    thread_pool = "thread-pool"
    awaited = "awaited"


def old_library_call():
    time.sleep(0.3)  # A driver, a file or an HTTP client without async support.


async def heartbeat(beats: list[float]):
    while True:
        await asyncio.sleep(0.01)
        beats.append(time.perf_counter())


@app.get("/work/{mode}")
async def work(mode: Mode):
    beats: list[float] = []
    heart = asyncio.create_task(heartbeat(beats))
    await asyncio.sleep(0)
    if mode is Mode.blocking:
        old_library_call()
    elif mode is Mode.thread_pool:
        await run_in_threadpool(old_library_call)
    else:
        await asyncio.sleep(0.3)
    count = len(beats)
    heart.cancel()
    with suppress(asyncio.CancelledError):
        await heart
    return {"mode": mode, "loop_attended_others": count > 2}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn blocking:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/work/blocking
curl http://127.0.0.1:8000/work/thread-pool
curl http://127.0.0.1:8000/work/awaited
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"mode":"blocking","loop_attended_others":false}

200 application/json
{"mode":"thread-pool","loop_attended_others":true}

200 application/json
{"mode":"awaited","loop_attended_others":true}
```

Com a chamada direta, o loop não atendeu ninguém. Com o thread pool e com `await`, o mesmo tempo de espera deixou o loop livre.

## Erros comuns

Olhar só o tempo da rota lenta: ele é igual nos três casos; quem sofre são os outros. Bloquear sem perceber: ler um arquivo grande, DNS, `requests`, um hash de senha. Mandar tudo para o thread pool: com 40 chamadas lentas, a próxima espera na fila.

## Segurança

Uma rota bloqueada basta para parar o serviço, então um serviço externo lento precisa de um timeout. No desenvolvimento, `PYTHONASYNCIODEBUG=1` faz o event loop avisar sobre passos com mais de 100 ms.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m08/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

Reinicie o servidor. Em um terminal, peça os dias de entrega várias vezes; em outro, peça o health ao mesmo tempo:

```bash
curl http://127.0.0.1:8000/products/CBL-001/delivery-days
curl http://127.0.0.1:8000/health
```

Corrija a rota mudando-a para `def`. Depois experimente a outra solução, com `run_in_threadpool`.

## Resumo

O que bloqueia não vai no event loop: use `def`, uma thread ou `await`.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Path operations síncronas ou assíncronas](../sync-vs-async/README.pt-BR.md) · [Próxima: Tarefas em segundo plano](../background-tasks/README.pt-BR.md)
