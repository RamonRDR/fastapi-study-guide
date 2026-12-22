# Path operations síncronas ou assíncronas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher entre def e async def e explicar como o FastAPI executa cada um

## Pré-requisitos

[Testes de contrato e de regressão](../../m07/contract-regression-tests/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

O FastAPI atende muitas requisições ao mesmo tempo em um processo. O event loop faz a coordenação: ele executa um trecho de código por vez e passa para outra requisição quando encontra um `await`.

Uma rota com `def` roda em um thread pool. Ela pode esperar com código normal, como o SQLAlchemy sem async, porque só a thread dela para. O pool tem 40 threads por padrão. Uma rota com `async def` roda no event loop, então tudo o que é lento dentro dela precisa de `await`.

A regra é curta. Se a biblioteca oferece `await`, use `async def`. Se a biblioteca é normal, use `def`. Se você não sabe, use `def`. A mesma regra vale para dependências, e os dois tipos podem ser misturados.

## Exemplos

Cada rota diz onde rodou:

O exemplo é o arquivo `inventory-service/steps/m08/examples/sync_or_async.py`:

```python
import asyncio
import time
from typing import Annotated

from fastapi import Depends, FastAPI

app = FastAPI(title="Sync or async")


def where() -> str:
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return "thread pool"
    return "event loop"


def sync_dependency() -> str:
    return where()


@app.get("/sync")
def sync_route():
    time.sleep(0.05)  # Waiting here is fine: only this thread stops.
    return {"route": where()}


@app.get("/async")
async def async_route():
    await asyncio.sleep(0.05)  # "await" lets the loop attend other requests.
    return {"route": where()}


@app.get("/mixed")
async def mixed_route(dependency: Annotated[str, Depends(sync_dependency)]):
    return {"route": where(), "dependency": dependency}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn sync_or_async:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/sync
curl http://127.0.0.1:8000/async
curl http://127.0.0.1:8000/mixed
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"route":"thread pool"}

200 application/json
{"route":"event loop"}

200 application/json
{"route":"event loop","dependency":"thread pool"}
```

A rota com `def` rodou em uma thread e a com `async def`, no event loop. Na última, a rota é async, mas a dependência dela com `def` foi para o thread pool.

## Erros comuns

Pensar que `async def` é sempre mais rápido: ajuda quando há espera, não quando há cálculo. Chamar uma função com `async def` sem `await`: ela não roda, e o Python só dá um aviso. Usar `time.sleep` ou um driver de banco normal dentro de `async def`: todas as requisições param.

## Segurança

Threads rodam ao mesmo tempo, então duas requisições podem mudar a mesma variável. Proteja os dados compartilhados com um lock ou deixe-os no banco.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m08/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

Leia `main.py` e escreva, para cada rota, onde ela roda e o que ela espera. Uma rota usa `async def` com uma chamada que não tem `await`. Encontre-a: a próxima lição a corrige.

## Resumo

`def` para bibliotecas normais, `async def` só quando o que é lento tem `await`.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: O event loop e chamadas bloqueantes](../event-loop-and-blocking/README.pt-BR.md)
