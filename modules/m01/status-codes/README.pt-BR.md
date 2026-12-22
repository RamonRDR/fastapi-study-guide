# Escolhendo status codes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Definir o status code de sucesso de cada path operation e usar os helpers de status

## Pré-requisitos

[Recebendo um corpo de requisição](../request-body-basics/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Sem instruções, o FastAPI responde 200 quando a função termina normalmente. O argumento `status_code` do decorator muda esse status de sucesso, que também vai para a documentação.

Escolha o que descreve o que aconteceu. 200: aqui está a resposta. 201: algo foi criado. 202: a requisição foi aceita, e o trabalho não terminou. 204: funcionou, e não há corpo.

O módulo `fastapi.status` tem nomes como `HTTP_201_CREATED`. São os mesmos números, mas o editor os completa e quem lê não precisa lembrar o significado.

## Exemplos

Uma criação, um pedido aceito para depois e uma remoção sem corpo:

O exemplo é o arquivo `inventory-service/steps/m01/examples/status_codes.py`:

```python
from fastapi import FastAPI, status

app = FastAPI(title="Status codes")
tasks = {1: "Count the cables"}


@app.get("/tasks")
def list_tasks():
    return tasks


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task():
    task_id = max(tasks, default=0) + 1
    tasks[task_id] = "New task"
    return {"id": task_id, "title": tasks[task_id]}


@app.post("/reports", status_code=status.HTTP_202_ACCEPTED)
def request_report():
    return {"message": "The report was requested."}


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    tasks.pop(task_id, None)
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn status_codes:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i -X POST http://127.0.0.1:8000/tasks
curl -i -X POST http://127.0.0.1:8000/reports
curl -i -X DELETE http://127.0.0.1:8000/tasks/1
curl http://127.0.0.1:8000/tasks
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
201 application/json
{"id":2,"title":"New task"}

202 application/json
{"message":"The report was requested."}

204 application/json

200 application/json
{"2":"New task"}
```

A resposta do DELETE tem o status 204 e nada depois dos headers. A lista final mostra que a tarefa 1 saiu e a tarefa 2 ficou.

## Erros comuns

Responder 200 com uma mensagem de erro no corpo: os clientes olham primeiro o status. Retornar conteúdo com 204: esse status não permite corpo. Colocar `status_code` na função em vez do decorator: ele vira um parâmetro de query.

## Segurança

Um 202 promete um trabalho que ainda não aconteceu. Só responda assim se o trabalho foi mesmo registrado; caso contrário, o cliente confia em algo que vai se perder.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m01/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Faça POST /products responder 201. Adicione DELETE /products/{sku} com 204, que remove o produto, e PUT /products/{sku}, que substitui os dados dele por um corpo `ProductData` e responde 200.

## Resumo

O status de sucesso fica no decorator: 201 para criação, 202 para trabalho aceito e 204 para resposta sem corpo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Recebendo um corpo de requisição](../request-body-basics/README.pt-BR.md) · [Próxima: Lendo headers e cookies](../headers-and-cookies/README.pt-BR.md)
