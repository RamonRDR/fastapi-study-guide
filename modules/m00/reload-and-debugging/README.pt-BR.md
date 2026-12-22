# Recarga automática, logs e depuração

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar a recarga automática durante o desenvolvimento e ler os logs do servidor para achar uma requisição com falha

## Pré-requisitos

[Estrutura do projeto e o Inventory Service](../project-layout/README.pt-BR.md), e a sua rota health na pasta start do M00.

## Conceitos

Com --reload, o Uvicorn vigia os arquivos Python e reinicia a aplicação quando algum muda. A opção --reload-dir limita a vigilância a uma pasta, para não varrer o ambiente virtual.

O log de acesso tem uma linha por requisição: cliente, método, path e status. Um status 4xx significa que o servidor recusou a requisição; um status 5xx significa que o servidor falhou ao tratá-la.

Quando seu código lança uma exceção inesperada, o cliente recebe 500 com um texto curto, e o traceback vai para o terminal do servidor. Leia-o de baixo para cima: a última linha diz qual foi o erro, e as linhas acima mostram onde aconteceu.

## Exemplos

Execute a sua aplicação da pasta start com recarga:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/start --host 127.0.0.1 --port 8000 --reload --reload-dir inventory-service/steps/m00/start
```

Mude o texto do status no health, salve e peça /health de novo sem reiniciar. Depois pare o servidor com Ctrl+C.

Agora depure uma rota com um erro proposital, do arquivo buggy.py da pasta solution:

```python
from fastapi import FastAPI

app = FastAPI(title="Inventory Service", version="0.0.1")


@app.get("/price")
def price():
    product = {"sku": "CBL-001", "priceCents": 1290}
    return {"price": product["price"]}
```

```bash
python -m uvicorn buggy:app --app-dir inventory-service/steps/m00/solution --host 127.0.0.1 --port 8000
```

Faça a requisição em um segundo terminal (curl.exe no Windows):

```bash
curl -i http://127.0.0.1:8000/price
```

## Resultados esperados

Com a recarga, salvar imprime uma linha dizendo que houve mudanças, e a próxima requisição mostra o texto novo. A rota com erro responde 500 com o texto Internal Server Error, e o terminal do servidor mostra algo assim, abreviado aqui:

```text
INFO:     127.0.0.1:50000 - "GET /price HTTP/1.1" 500 Internal Server Error
ERROR:    Exception in ASGI application
Traceback (most recent call last):
  ...
    return {"price": product["price"]}
                     ~~~~~~~^^^^^^^^^
KeyError: 'price'
```

O dicionário tem a chave priceCents, e não price. A linha de marcação abaixo do código pode variar entre versões do Python.

## Erros comuns

Procurar a causa na saída do curl: o cliente só recebe um texto genérico, e a causa está no terminal do servidor. Ler só a primeira linha do traceback: comece pela última. Nada recarrega: o arquivo está fora do --reload-dir ou não foi salvo. Um erro de sintaxe durante a recarga: as requisições ficam esperando sem resposta até você corrigir e salvar o arquivo, e então o Uvicorn tenta de novo.

## Segurança

Use --reload só durante o desenvolvimento. Não envie tracebacks aos clientes, porque eles revelam código e caminhos de arquivos, e não grave senhas ou tokens nos logs.

## Atividade guiada

Copie buggy.py para fixed.py na mesma pasta e corrija a rota ali, para que ela retorne o preço em centavos. Execute o mesmo comando com fixed:app no lugar de buggy:app, peça /price e confira se a linha do log agora termina com 200 OK.

## Resumo

A recarga encurta o ciclo de edição, o log de acesso mostra qual requisição falhou, e a última linha do traceback diz por quê.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Estrutura do projeto e o Inventory Service](../project-layout/README.pt-BR.md) · [Próxima: Chamando sua API com curl e Python](../calling-your-api/README.pt-BR.md)
