# Configuração de CORS

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Configurar o CORSMiddleware com origens, métodos e headers explícitos

## Pré-requisitos

[API keys e headers de segurança](../api-keys-and-security-headers/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Um navegador não deixa a página de uma origem ler as respostas de outra. Uma origem é o esquema, o host e a porta juntos. O CORS é como o servidor diz quais outras origens podem ler.

Antes de uma requisição que não é simples, como um PUT ou uma com `Authorization`, o navegador envia um preflight: um OPTIONS que pergunta se a origem, o método e os headers são aceitos. `CORSMiddleware` responde.

Liste exatamente as origens, os métodos e os headers que a sua página usa. `max_age` diz por quantos segundos o navegador pode lembrar o preflight.

## Exemplos

A página deste exemplo ficaria em `http://127.0.0.1:5500`. Os comandos imitam o que o navegador envia:

O exemplo é o arquivo `inventory-service/steps/m06/examples/cors.py`:

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="CORS")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_methods=["GET", "PUT"],
    allow_headers=["Authorization", "Content-Type"],
    max_age=600,
)


@app.get("/stock")
def read_stock():
    return {"CBL-001": 120}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn cors:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:5500"
curl -i http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:9999"
curl -i -X OPTIONS http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:5500" -H "Access-Control-Request-Method: PUT"
curl -i -X OPTIONS http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:9999" -H "Access-Control-Request-Method: PUT"
curl -i -X OPTIONS http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:5500" -H "Access-Control-Request-Method: DELETE"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
access-control-allow-origin: http://127.0.0.1:5500
vary: Origin
{"CBL-001":120}

200 application/json
{"CBL-001":120}

200 text/plain
access-control-allow-origin: http://127.0.0.1:5500
access-control-allow-methods: GET, PUT
access-control-max-age: 600
OK

400 text/plain
Disallowed CORS origin

400 text/plain
Disallowed CORS method
```

A origem conhecida recebeu `access-control-allow-origin`. A outra também recebeu os dados, mas sem esse header, e um navegador não os entregaria à página. Os três preflights mostram uma requisição aceita, uma origem desconhecida e um método que não está na lista.

## Erros comuns

Usar `*` para terminar rápido: isso abre a leitura a qualquer página. Junto com `allow_credentials=True` é perigoso: o middleware aceita a origem de quem pede, então qualquer página consegue ler respostas privadas com os cookies da pessoa. Escrever a origem com uma barra no fim ou sem a porta: ela não coincide. Um erro 500 que aparece como erro de CORS: olhe primeiro o log do servidor.

## Segurança

O CORS protege o usuário de um navegador e não protege a API: o curl e outros programas o ignoram. A autenticação continua necessária em toda rota.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m06/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Adicione `CORSMiddleware` com a origem `http://127.0.0.1:5500`, os métodos GET e PUT e os headers `Authorization` e `Content-Type`. Adicione-o por último, para que seja a camada mais externa. Teste um preflight para PUT com um comando seu.

## Resumo

O CORS lista quem pode ler no navegador; ele não é controle de acesso.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: API keys e headers de segurança](../api-keys-and-security-headers/README.pt-BR.md) · [Próxima: Segredos, limites de taxa e hardening](../secrets-and-hardening/README.pt-BR.md)
