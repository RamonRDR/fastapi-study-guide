# Lendo headers e cookies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler headers e cookies da requisição com parâmetros Header e Cookie

## Pré-requisitos

[Escolhendo status codes](../status-codes/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Os headers levam informações sobre a requisição, como o idioma preferido ou um identificador para rastreamento. Cookies são valores pequenos que o navegador guarda e envia de volta no header Cookie.

Sem um marcador, um argumento simples é parâmetro de query. `Header()` e `Cookie()` dentro de `Annotated` dizem ao FastAPI para procurar em outro lugar.

Nomes de headers usam hífens, que nomes Python não podem ter. O FastAPI converte o sublinhado: `x_request_id` lê X-Request-ID. Maiúsculas e minúsculas não fazem diferença em nomes de headers.

## Exemplos

Uma rota lê dois headers e um cookie, todos com valor padrão:

O exemplo é o arquivo `inventory-service/steps/m01/examples/headers_and_cookies.py`:

```python
from typing import Annotated

from fastapi import Cookie, FastAPI, Header

app = FastAPI(title="Headers and cookies")


@app.get("/context")
def read_context(
    x_request_id: Annotated[str | None, Header()] = None,
    accept_language: Annotated[str, Header()] = "en",
    theme: Annotated[str, Cookie()] = "light",
):
    return {"requestId": x_request_id, "language": accept_language, "theme": theme}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn headers_and_cookies:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/context -H "X-Request-ID: abc-123" -H "Accept-Language: pt-BR" -b "theme=dark"
curl http://127.0.0.1:8000/context
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"requestId":"abc-123","language":"pt-BR","theme":"dark"}

200 application/json
{"requestId":null,"language":"en","theme":"light"}
```

A primeira resposta mostra os valores enviados. Na segunda, o curl não enviou nenhum deles, então aparecem os padrões.

## Erros comuns

O valor é sempre o padrão: falta o marcador, ou o nome no código não corresponde ao header. Testar cookies em /docs: o navegador não deixa a página definir o header Cookie, então use o curl. Tornar um header obrigatório sem necessidade: ferramentas que não o enviam recebem 422.

## Segurança

O cliente controla todos os headers e cookies, então nenhum deles prova quem ele é. Não decida permissões com base em um header como X-User e não grave tokens ou cookies nos logs.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m01/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Faça GET /products/{sku} ler o header opcional X-Request-ID e devolvê-lo no campo `requestId`, junto com o produto. Teste com e sem o header.

## Resumo

Use `Header()` e `Cookie()` em `Annotated`; sublinhados viram hífens, e os valores são dados do cliente, não provas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Escolhendo status codes](../status-codes/README.pt-BR.md) · [Próxima: Ordem de rotas, conflitos e semântica dos métodos](../route-order-and-methods/README.pt-BR.md)
