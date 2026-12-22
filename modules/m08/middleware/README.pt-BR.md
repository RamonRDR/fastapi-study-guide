# Middleware e tempo de requisição

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever um middleware que mede o tempo da requisição e adiciona um ID de requisição

## Pré-requisitos

[Streaming e respostas grandes](../streaming-responses/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Um middleware é código em volta de toda requisição. Ele roda antes da rota, chama `call_next` e recebe a resposta. É o lugar do que todas as rotas precisam: um identificador, o tempo, headers.

O request ID liga tudo o que aconteceu com uma requisição. Quando um usuário relata um erro, esse número encontra as linhas do log. Aceite o ID que vem de outro serviço, para que o mesmo número siga a requisição em todos, mas só depois de validá-lo.

`time.perf_counter` mede durações. O header `Server-Timing` mostra o tempo nas ferramentas do navegador. O último middleware adicionado é o mais externo.

## Exemplos

Este middleware identifica, mede e registra cada requisição:

O exemplo é o arquivo `inventory-service/steps/m08/examples/request_id.py`:

```python
import logging
import re
import time
from uuid import uuid4

from fastapi import FastAPI, Request

app = FastAPI(title="Request ID")
logger = logging.getLogger("uvicorn.error")
VALID_ID = re.compile(r"[A-Za-z0-9-]{8,64}")


@app.middleware("http")
async def identify_and_measure(request: Request, call_next):
    received = request.headers.get("X-Request-ID", "")
    request.state.request_id = received if VALID_ID.fullmatch(received) else uuid4().hex
    start = time.perf_counter()
    response = await call_next(request)
    milliseconds = (time.perf_counter() - start) * 1000
    response.headers["X-Request-ID"] = request.state.request_id
    response.headers["Server-Timing"] = f"app;dur={milliseconds:.1f}"
    logger.info("%s %s %s %d %.1f ms", request.state.request_id, request.method, request.url.path,
                response.status_code, milliseconds)
    return response


@app.get("/stock")
def read_stock(request: Request):
    return {"CBL-001": 120, "used_the_received_id": request.state.request_id == request.headers.get("X-Request-ID")}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn request_id:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i http://127.0.0.1:8000/stock -H "X-Request-ID: practice-0001"
curl -i http://127.0.0.1:8000/stock -H "X-Request-ID: bad id!"
curl -i http://127.0.0.1:8000/stock
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
x-request-id: practice-0001
{"CBL-001":120,"used_the_received_id":true}

200 application/json
{"CBL-001":120,"used_the_received_id":false}

200 application/json
{"CBL-001":120,"used_the_received_id":false}
```

O primeiro ID era válido e voltou igual. O segundo tem um espaço e um `!`, então o servidor criou outro. Sem o header, ele também criou um. As suas respostas têm ainda `server-timing`, e o log do servidor tem uma linha para cada requisição.

## Erros comuns

Medir com `time.time()`: o relógio pode ser corrigido no meio; use `perf_counter`. Colocar no middleware uma regra de só algumas rotas: use uma dependência. Ler o corpo ali: uploads grandes vão para a memória. O tempo inclui a rota, não o envio de uma resposta longa em partes.

## Segurança

Um header do cliente não é confiável: sem validação, uma quebra de linha ou um texto muito longo falsificaria o log. Não registre tokens, senhas, corpos nem queries completas.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m08/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

Escreva o middleware em `main.py`: valide o ID com a mesma regra, crie um com `uuid4` quando precisar, devolva-o na resposta e registre método, caminho, status e tempo. Compare os tempos das rotas no log: qual é a mais lenta?

## Resumo

Um middleware dá a cada requisição uma identidade e um tempo medido.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Streaming e respostas grandes](../streaming-responses/README.pt-BR.md) · [Próxima: Medindo desempenho](../measuring-performance/README.pt-BR.md)
