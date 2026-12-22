# GraphQL e WebSockets em resumo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar REST com GraphQL e WebSockets e reconhecer quando cada um se encaixa

## Pré-requisitos

[Depreciação e sunset](../deprecation/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

REST tem muitos endereços, e o servidor decide o formato de cada resposta. Ele funciona com os caches, os status e as ferramentas do HTTP. É o melhor começo para a maioria das APIs.

GraphQL tem um endereço, e o cliente escreve quais campos quer. Serve quando muitas telas diferentes precisam de partes diferentes de dados relacionados. O custo: o cache por endereço não funciona, uma consulta pode ser muito pesada, e a permissão precisa ser conferida em cada campo. Uma consulta é assim:

```text
query {
  product(sku: "CBL-001") {
    name
    quantity
  }
}
```

Um WebSocket é uma conexão que fica aberta, e os dois lados enviam mensagens a qualquer momento. Serve para conversas, jogos e painéis ao vivo. O custo: as conexões ocupam o servidor, e você precisa tratar a reconexão. Se só o servidor envia, server-sent events são mais simples.

## Exemplos

O FastAPI tem WebSockets, e o `TestClient` consegue conversar com eles:

O exemplo é o arquivo `inventory-service/steps/m09/examples/test_stock_socket.py`:

```python
import pytest
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect
from stock_socket import app

client = TestClient(app)


def test_rest_needs_one_request_for_each_answer():
    assert client.get("/stock/CBL-001").json() == {"sku": "CBL-001", "quantity": 120}


def test_socket_keeps_the_conversation_open():
    with client.websocket_connect("/stock/CBL-001/changes") as socket:
        socket.send_json({"change": -2})
        assert socket.receive_json() == {"sku": "CBL-001", "quantity": 118}
        socket.send_json({"change": 5})
        assert socket.receive_json() == {"sku": "CBL-001", "quantity": 123}


def test_unknown_product_is_refused():
    with pytest.raises(WebSocketDisconnect) as closed, client.websocket_connect("/stock/XXX-999/changes"):
        pass
    assert closed.value.code == 1008


def test_sockets_are_not_in_openapi():
    assert list(app.openapi()["paths"]) == ["/stock/{sku}"]
```

`inventory-service/steps/m09/examples/stock_socket.py`:

```python
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, WebSocketException, status

app = FastAPI(title="Stock by WebSocket")
stock = {"CBL-001": 120}


@app.get("/stock/{sku}")
def read_stock(sku: str):
    return {"sku": sku, "quantity": stock.get(sku, 0)}


@app.websocket("/stock/{sku}/changes")
async def follow_stock(socket: WebSocket, sku: str):
    if sku not in stock:
        raise WebSocketException(status.WS_1008_POLICY_VIOLATION, "Unknown product.")
    await socket.accept()
    try:
        while True:
            change = await socket.receive_json()
            stock[sku] += int(change["change"])
            await socket.send_json({"sku": sku, "quantity": stock[sku]})
    except WebSocketDisconnect:
        pass  # The client closed the connection.
```

Execute estes comandos nesta ordem. Cada um é seguido da sua saída:

```bash
python -m pytest -q inventory-service/steps/m09/examples/test_stock_socket.py
```

```text
.... [100%]
4 passed
```

## Resultados esperados

Com REST, cada pergunta teve uma resposta. No socket, duas mensagens usaram a mesma conexão. O produto desconhecido foi recusado com o código 1008. O último teste mostra que o OpenAPI não descreve WebSockets: documente as mensagens em outro lugar.

## Erros comuns

Escolher GraphQL porque é moderno: comece pelas necessidades do cliente. Usar um WebSocket para perguntar algo uma vez: um GET basta. Guardar a lista de conexões na memória com vários workers: cada processo conhece só as suas.

## Segurança

O CORS não protege WebSockets: confira o header `Origin` e a identidade antes do `accept`. Em GraphQL, limite a profundidade e o custo das consultas. Este guia não instala uma biblioteca de GraphQL, e o uvicorn deste lock precisa do pacote `websockets` para servir WebSockets fora dos testes.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m09/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Para cada caso, escreva se você usaria REST, GraphQL, um WebSocket ou server-sent events, e por quê: um catálogo público, um chat entre funcionários, um painel que mostra o estoque ao vivo, uma aplicação com dez telas diferentes dos mesmos dados. Depois compare o seu serviço com a referência abaixo.

Para comparar com a referência, pare o seu servidor e execute a solução:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/solution --host 127.0.0.1 --port 8000
```

Envie estas requisições:

```bash
curl -i http://127.0.0.1:8000/products/CBL-001
curl http://127.0.0.1:8000/v2/products/CBL-001
curl -i http://127.0.0.1:8000/v2/products/XXX-999
curl http://127.0.0.1:8000/contract-summary
```

As respostas, na ordem:

```text
200 application/json
deprecation: @1896048000
sunset: Wed, 31 Jul 2030 00:00:00 GMT
link: </v2/products>; rel="successor-version"
{"sku":"CBL-001","name":"USB-C cable 1 m","price":12.9}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290}

404 application/json
{"detail":"Product not found."}

200 application/json
{"GET /health":"health","GET /products":"list_products_v1 (deprecated)","GET /products/{sku}":"read_product_v1 (deprecated)","GET /v2/products":"list_products","GET /v2/products/{sku}":"read_product"}
```

## Resumo

REST por padrão, GraphQL para leituras muito diferentes, WebSocket para conversas nos dois sentidos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Depreciação e sunset](../deprecation/README.pt-BR.md)
