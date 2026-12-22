# Lançando HTTPException

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Lançar HTTPException com o status, o detail e os headers corretos

## Pré-requisitos

[Separando rotas, serviços e repositórios](../../m03/service-layer/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

`HTTPException` encerra a requisição com um status e uma explicação. Ela é lançada, não retornada: o código depois dela não é executado, em qualquer profundidade de funções.

O segundo argumento, `detail`, vai para o corpo. Pode ser um texto ou uma estrutura, como um dicionário, útil quando o programa do cliente precisa reagir a um código.

Alguns status pedem um header. 503 e 429 podem dizer quando tentar de novo, com `Retry-After`; 401 diz como se autenticar, com `WWW-Authenticate`. O argumento `headers` os acrescenta.

## Exemplos

Três falhas: algo que não existe, um conflito com o estado atual e um problema temporário:

O exemplo é o arquivo `inventory-service/steps/m04/examples/http_exception.py`:

```python
from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="HTTPException")
products = {"CBL-001": 0}


@app.get("/products/{sku}")
def read_product(sku: str):
    if sku not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.")
    return {"sku": sku, "quantity": products[sku]}


@app.post("/products/{sku}/reservations", status_code=status.HTTP_201_CREATED)
def reserve(sku: str):
    if products.get(sku, 0) == 0:
        raise HTTPException(status.HTTP_409_CONFLICT, {"code": "out_of_stock", "sku": sku})
    return {"reserved": sku}


@app.get("/reports")
def read_report():
    raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "The report is being prepared.",
                        headers={"Retry-After": "30"})
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn http_exception:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i http://127.0.0.1:8000/products/ZZZ-999
curl -i -X POST http://127.0.0.1:8000/products/CBL-001/reservations
curl -i http://127.0.0.1:8000/reports
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
404 application/json
{"detail":"Product not found."}

409 application/json
{"detail":{"code":"out_of_stock","sku":"CBL-001"}}

503 application/json
retry-after: 30
{"detail":"The report is being prepared."}
```

404 para um produto ausente, 409 porque a reserva entra em conflito com um estoque zerado, e 503 com o header que sugere esperar 30 segundos.

## Erros comuns

Escrever `return HTTPException(...)`: o cliente recebe 200 ou um erro interno, então use `raise`. Um `except Exception` amplo em volta da rota: ele também captura a sua HTTPException. Um 400 para tudo: o cliente não sabe o que fazer.

## Segurança

Diga o que aconteceu, não como funciona por dentro. Quando até a existência de um recurso é privada, responda 404 em vez de 403.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m04/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Confira se a aplicação responde:

```bash
curl http://127.0.0.1:8000/health
```

Peça um produto que não existe e veja o 500. Faça GET /products/{sku} responder 404 e POST /products responder 409 para um SKU repetido, os dois com `HTTPException`.

## Resumo

`raise HTTPException` com o status que diz ao cliente o que fazer, um `detail` claro e, quando ajudar, headers.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Handlers de exceção personalizados](../exception-handlers/README.pt-BR.md)
