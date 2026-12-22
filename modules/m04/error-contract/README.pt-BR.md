# Um contrato de erro consistente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Definir um único formato de erro para 404, 409, 422 e 500 e aplicá-lo a todas as rotas

## Pré-requisitos

[Handlers de exceção personalizados](../exception-handlers/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Por padrão, uma API tem vários formatos de erro: um texto em `detail`, uma lista em `detail` para o 422 e texto simples para o 500. O cliente precisa de um código para cada um. Um contrato fixa um formato só.

Problem Details, da RFC 9457, é um formato pronto: `type`, `title`, `status` e `detail`, com o media type application/problem+json. Você pode acrescentar campos, como `errors` para a validação.

Três handlers cobrem tudo. O da `HTTPException` do Starlette inclui rotas desconhecidas e métodos errados; o de `RequestValidationError` trata o 422; o de `Exception` trata o que ninguém esperava.

## Exemplos

A função `problem` é o único lugar que monta um erro:

O exemplo é o arquivo `inventory-service/steps/m04/examples/error_contract.py`:

```python
from http import HTTPStatus

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI(title="Error contract")


class ProblemResponse(JSONResponse):
    media_type = "application/problem+json"


def problem(status: int, detail: str, headers=None, **extra) -> ProblemResponse:
    # Older Python versions still use the previous name of 422.
    title = "Unprocessable Content" if status == 422 else HTTPStatus(status).phrase
    body = {"type": "about:blank", "title": title, "status": status, "detail": detail, **extra}
    return ProblemResponse(body, status_code=status, headers=headers)


@app.exception_handler(StarletteHTTPException)
async def http_error(request: Request, exc: StarletteHTTPException):
    return problem(exc.status_code, str(exc.detail), headers=exc.headers)


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    errors = [{"loc": list(error["loc"]), "type": error["type"]} for error in exc.errors()]
    return problem(422, "The request has invalid data.", errors=errors)


@app.exception_handler(Exception)
async def unexpected_error(request: Request, exc: Exception):
    return problem(500, "Unexpected error. Try again later.")


@app.get("/products/{product_id}")
def read_product(product_id: int):
    if product_id == 99:
        raise RuntimeError("database password is wrong")
    if product_id != 1:
        raise HTTPException(404, "Product not found.")
    return {"id": 1, "name": "USB-C cable 1 m"}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn error_contract:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/products/1
curl -i http://127.0.0.1:8000/products/2
curl -i http://127.0.0.1:8000/products/abc
curl -i -X DELETE http://127.0.0.1:8000/products/1
curl -i http://127.0.0.1:8000/products/99
curl -i http://127.0.0.1:8000/nowhere
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"id":1,"name":"USB-C cable 1 m"}

404 application/problem+json
{"type":"about:blank","title":"Not Found","status":404,"detail":"Product not found."}

422 application/problem+json
{"type":"about:blank","title":"Unprocessable Content","status":422,"detail":"The request has invalid data.","errors":[{"loc":["path","product_id"],"type":"int_parsing"}]}

405 application/problem+json
allow: GET
{"type":"about:blank","title":"Method Not Allowed","status":405,"detail":"Method Not Allowed"}

500 application/problem+json
{"type":"about:blank","title":"Internal Server Error","status":500,"detail":"Unexpected error. Try again later."}

404 application/problem+json
{"type":"about:blank","title":"Not Found","status":404,"detail":"Not Found"}
```

Seis situações, um formato. No produto 99, o motivo real ficou no terminal do servidor, com o traceback, e o cliente recebeu um texto neutro. O 405 manteve o header `allow`.

## Erros comuns

Registrar o handler da `HTTPException` do FastAPI em vez da do Starlette: rotas desconhecidas mantêm o formato padrão. Esquecer `headers=exc.headers`: Allow e Retry-After somem. Um handler de `Exception` que esconde o erro sem log: aqui o servidor ainda registra o traceback.

## Segurança

Este handler de validação envia só `loc` e `type`. O padrão também repete em `input` o valor recebido, que poderia ser uma senha.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m04/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Leve a função `problem` e os três handlers para a sua aplicação e faça o handler de `InventoryError` usá-la também. Teste 404, 405, 409 e 422 e compare o media type de cada um.

## Resumo

Uma função monta os erros, poucos handlers a chamam, e o cliente aprende um formato só.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Handlers de exceção personalizados](../exception-handlers/README.pt-BR.md) · [Próxima: Classes de resposta e media types](../response-classes/README.pt-BR.md)
