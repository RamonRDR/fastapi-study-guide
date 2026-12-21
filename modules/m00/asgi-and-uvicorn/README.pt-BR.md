# ASGI e o servidor Uvicorn

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Descrever a interface ASGI e executar uma aplicação com o uvicorn em 127.0.0.1

## Pré-requisitos

[Python, ambientes virtuais e dependências fixadas](../python-environment/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

ASGI é o acordo entre um servidor web Python e uma aplicação web Python. O servidor fala HTTP na rede; a aplicação é algo que o servidor consegue chamar com três argumentos: scope, receive e send.

O scope descreve a requisição, como o tipo, o método e o path. A aplicação usa await em receive para obter o corpo da requisição e await em send para entregar a resposta em partes: primeiro o status e os headers, depois o corpo.

O Uvicorn é um servidor ASGI. Você diz onde está a aplicação com módulo:variável, então main:app significa a variável app no arquivo main.py. Um objeto FastAPI também é uma aplicação ASGI, e por isso o Uvicorn consegue executá-lo.

## Exemplos

Você raramente vai escrever ASGI à mão, mas uma aplicação mínima mostra o acordo. Ela está no arquivo asgi_hello.py da pasta de solução do M00:

```python
async def app(scope, receive, send):
    if scope["type"] != "http":
        return
    await send({
        "type": "http.response.start",
        "status": 200,
        "headers": [(b"content-type", b"text/plain")],
    })
    await send({"type": "http.response.body", "body": b"Hello from ASGI"})
```

Execute-a em um terminal:

```bash
python -m uvicorn asgi_hello:app --app-dir inventory-service/steps/m00/solution --host 127.0.0.1 --port 8000
```

Envie uma requisição de um segundo terminal (curl.exe no Windows):

```bash
curl -i http://127.0.0.1:8000/
```

## Resultados esperados

O Uvicorn imprime linhas como estas, com outro número de processo, e continua rodando:

```text
INFO:     Started server process [4242]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

O comando curl imprime a linha de status HTTP/1.1 200 OK, alguns headers e o texto Hello from ASGI. Pressione Ctrl+C no primeiro terminal para parar o servidor.

## Erros comuns

Error loading ASGI app: o nome do módulo ou da variável está errado, ou o --app-dir aponta para outra pasta. Address already in use: outro programa está com a porta 8000, então pare-o ou use outra porta no comando e na URL. Executar main.py só com python e não ver nada: o arquivo apenas define a aplicação, e um servidor precisa executá-la.

## Segurança

Mantenha --host 127.0.0.1. O endereço 0.0.0.0 faz o servidor aceitar conexões de outras máquinas da sua rede, e estes exemplos não têm proteção para isso.

## Atividade guiada

Troque o corpo em asgi_hello.py por um texto seu, reinicie o servidor e faça a requisição de novo. Depois mude o status para 404 e observe que o texto continua chegando. No final, desfaça as mudanças.

## Resumo

O ASGI define como um servidor chama uma aplicação; o Uvicorn é o servidor, e módulo:variável diz qual aplicação ele executa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Python, ambientes virtuais e dependências fixadas](../python-environment/README.pt-BR.md) · [Próxima: Sua primeira aplicação FastAPI](../first-application/README.pt-BR.md)
