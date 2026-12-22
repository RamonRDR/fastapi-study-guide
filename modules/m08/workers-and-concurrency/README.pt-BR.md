# Workers, concorrência e limites

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar os workers do uvicorn, os limites de concorrência e quando uma fila de tarefas é necessária

## Pré-requisitos

[Medindo desempenho](../measuring-performance/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Um processo do uvicorn usa cerca de um núcleo de CPU para o Python. Com `--workers 4`, o uvicorn inicia quatro processos que dividem a mesma porta. Cada um tem a própria memória, o próprio event loop e as próprias conexões com o banco.

Então nada importante pode morar em uma variável global: um contador, uma sessão ou um cache teria um valor diferente em cada processo. Use o banco ou um serviço como o Redis.

Todo recurso tem um limite. Quando ele está cheio, recusar rápido com 503 é melhor que deixar todos esperando. `--limit-concurrency` faz isso para o processo inteiro, e um semáforo faz para uma rota cara.

Uma fila de tarefas, como Celery, Dramatiq ou RQ, é necessária quando o trabalho é longo, precisa de novas tentativas, deve sobreviver a um reinício ou usa muita CPU. A rota salva o trabalho e responde 202, e outros processos o fazem.

## Exemplos

O exemplo tem um contador na memória e um relatório que aceita dois por vez. A simulação pede cinco relatórios juntos:

O exemplo é o arquivo `inventory-service/steps/m08/examples/workers.py`:

```python
import asyncio
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query

app = FastAPI(title="Workers and concurrency")
visits = 0
report_slots = asyncio.Semaphore(2)


@app.get("/visits")
async def count_visit():
    global visits
    visits += 1  # Each worker process has its own number.
    return {"visits_in_this_process": visits}


@app.get("/report")
async def report():
    if report_slots.locked():
        raise HTTPException(503, "Too many reports now.", headers={"Retry-After": "5"})
    async with report_slots:
        await asyncio.sleep(0.05)
        return {"report": "ready"}


@app.get("/simulation")
async def simulate(jobs: Annotated[int, Query(ge=1, le=20)] = 5):
    async def one():
        try:
            return (await report())["report"]
        except HTTPException as error:
            return str(error.status_code)

    results = await asyncio.gather(*(one() for _ in range(jobs)))
    return {"ready": results.count("ready"), "refused": results.count("503")}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn workers:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/visits
curl http://127.0.0.1:8000/visits
curl http://127.0.0.1:8000/report
curl http://127.0.0.1:8000/simulation?jobs=5
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"visits_in_this_process":1}

200 application/json
{"visits_in_this_process":2}

200 application/json
{"report":"ready"}

200 application/json
{"ready":2,"refused":3}
```

Com um processo, o contador vai de 1 para 2. Na simulação, dois relatórios ficaram prontos e três foram recusados na hora. Se você adicionar `--workers 2` ao comando e repetir `/visits`, os números se misturam, porque há dois contadores.

## Erros comuns

Usar `--workers` com `--reload`: eles não funcionam juntos. Mais workers do que a máquina suporta: a memória acaba e a CPU troca de um para outro o tempo todo; comece com o número de núcleos e meça. 4 workers com 15 conexões cada: o banco recebe até 60.

## Segurança

Os limites em memória do módulo M06 também contam por processo. Com 4 workers, um limite de 5 tentativas pode permitir 20.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m08/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

Procure variáveis globais em `main.py` e decida quais falhariam com dois workers. Depois adicione `--workers 2` ao seu comando, crie um alerta e leia-o várias vezes: às vezes ele não é encontrado. Escreva onde esse dado deveria morar.

Para comparar com a referência, pare o seu servidor e execute a solução:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/solution --host 127.0.0.1 --port 8000
```

Envie estas requisições:

```bash
curl -i http://127.0.0.1:8000/products -H "X-Request-ID: practice-0001"
curl -i http://127.0.0.1:8000/products.csv
curl http://127.0.0.1:8000/products/CBL-001/delivery-days
curl -i -X POST http://127.0.0.1:8000/products/LMP-001/alerts
curl http://127.0.0.1:8000/products/LMP-001/alerts
curl -i -X POST http://127.0.0.1:8000/products/XXX-999/alerts
```

As respostas, na ordem:

```text
200 application/json
x-request-id: practice-0001
x-query-count: 1
[{"sku":"CBL-001","name":"USB-C cable 1 m","supplier":"Fictional Cables"},{"sku":"LMP-001","name":"Desk lamp","supplier":"Fictional Lights"},{"sku":"MSE-001","name":"Wireless mouse","supplier":"Fictional Devices"}]

200 text/csv
transfer-encoding: chunked
sku,quantity
CBL-001,120
LMP-001,25
MSE-001,60

200 application/json
{"sku":"CBL-001","days":7}

202 application/json
{"sku":"LMP-001","alert":"pending"}

200 application/json
{"sku":"LMP-001","alert":"sent"}

404 application/json
{"detail":"Product not found."}
```

## Resumo

Processos não dividem memória; limite o que é caro e mande o trabalho longo para uma fila.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Medindo desempenho](../measuring-performance/README.pt-BR.md)
