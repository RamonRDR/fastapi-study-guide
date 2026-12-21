# Sua primeira aplicação FastAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever e executar uma aplicação mínima que responde a um health check em JSON

## Pré-requisitos

[ASGI e o servidor Uvicorn](../asgi-and-uvicorn/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma path operation junta um método HTTP, um path e uma função Python. O decorator @app.get registra a função que vem logo depois dele para requisições GET a um path.

Quando a função retorna um dicionário, o FastAPI o converte em JSON, define o content type e responde com o status 200. Um path que ninguém registrou recebe 404.

Um health check é uma rota pequena que diz se o serviço está no ar. Pessoas e ferramentas de monitoramento a chamam antes de olhar qualquer outra coisa.

## Exemplos

Inicie a aplicação da pasta start do M00, que ainda não tem rotas:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/start --host 127.0.0.1 --port 8000
```

Em um segundo terminal, peça /health e veja o 404:

```bash
curl -i http://127.0.0.1:8000/health
```

Pare o servidor com Ctrl+C. Abra o main.py da pasta start e complete-o até ficar assim:

```python
from fastapi import FastAPI

app = FastAPI(title="Inventory Service", version="0.0.1")


@app.get("/health")
def health():
    return {"status": "ok"}
```

Inicie o servidor de novo com o mesmo comando e repita o curl. Para comparar com a referência, execute a solução:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/solution --host 127.0.0.1 --port 8000
```

## Resultados esperados

Antes da mudança, a resposta é o status 404 com o corpo `{"detail":"Not Found"}`. Depois dela, a resposta traz estas linhas, junto com os headers date e server:

```text
HTTP/1.1 200 OK
content-length: 15
content-type: application/json

{"status":"ok"}
```

## Erros comuns

Continua 404 depois de editar: o arquivo não foi salvo ou o servidor não foi reiniciado. 405 Method Not Allowed: o path existe, mas não para o método enviado. Um IndentationError ou SyntaxError ao iniciar: leia o fim da mensagem, que indica o arquivo e a linha. Esquecer o sinal @: a função existe, mas nenhuma rota é registrada.

## Segurança

Um health check costuma ficar aberto a quem alcança o serviço. Retorne só que ele funciona, nunca senhas, caminhos ou configurações.

## Atividade guiada

No main.py da pasta start, adicione uma segunda rota, GET /about, que retorna o nome do serviço e do seu depósito fictício. Inicie o servidor com o comando da pasta start, faça a requisição com curl e confira o status e o content type.

## Resumo

Crie o app, registre uma função com @app.get, retorne um dicionário, e o FastAPI responde com JSON e status 200.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: ASGI e o servidor Uvicorn](../asgi-and-uvicorn/README.pt-BR.md) · [Próxima: Documentação interativa: Swagger UI e ReDoc](../interactive-docs/README.pt-BR.md)
