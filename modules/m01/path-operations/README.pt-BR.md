# Path operations e métodos HTTP

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Declarar path operations GET, POST, PUT, PATCH e DELETE com decorators

## Pré-requisitos

[Chamando sua API com curl e Python](../../m00/calling-your-api/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma path operation é a combinação de um path com um método HTTP. O FastAPI tem um decorator para cada método: `@app.get`, `@app.post`, `@app.put`, `@app.patch` e `@app.delete`.

Cada método carrega uma intenção. GET lê. POST cria algo ou inicia uma ação. PUT substitui o recurso inteiro. PATCH muda uma parte dele. DELETE remove. O framework não impõe isso: é o seu código que precisa cumprir a promessa.

O mesmo path pode ter várias operações, uma por método, cada uma com sua função. O nome da função é livre, mas um nome claro ajuda, porque aparece na documentação.

## Exemplos

Esta aplicação guarda um contador de estoque na memória. Ela ainda não precisa de dados da requisição, então você pode olhar só para os métodos.

O exemplo é o arquivo `inventory-service/steps/m01/examples/path_operations.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="Stock counter")
counter = {"value": 0, "reviewed": False}


@app.get("/counter")
def read_counter():
    return counter


@app.post("/counter/entries")
def add_entry():
    counter["value"] += 1
    return counter


@app.put("/counter")
def replace_counter():
    counter.update({"value": 100, "reviewed": False})
    return counter


@app.patch("/counter")
def mark_reviewed():
    counter["reviewed"] = True
    return counter


@app.delete("/counter")
def reset_counter():
    counter.update({"value": 0, "reviewed": False})
    return counter
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn path_operations:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/counter
curl -X POST http://127.0.0.1:8000/counter/entries
curl -X PUT http://127.0.0.1:8000/counter
curl -X PATCH http://127.0.0.1:8000/counter
curl -X DELETE http://127.0.0.1:8000/counter
curl -i -X DELETE http://127.0.0.1:8000/counter/entries
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"value":0,"reviewed":false}

200 application/json
{"value":1,"reviewed":false}

200 application/json
{"value":100,"reviewed":false}

200 application/json
{"value":100,"reviewed":true}

200 application/json
{"value":0,"reviewed":false}

405 application/json
{"detail":"Method Not Allowed"}
```

O PUT grava o contador inteiro, por isso `reviewed` volta a false; o PATCH muda só `reviewed` e mantém o valor. A última requisição usa um path que existe com um método que ninguém declarou, e a resposta é 405.

## Erros comuns

Usar GET para mudar dados: navegadores e caches podem repetir um GET sem perguntar. Duas funções com o mesmo método e path: só a primeira responde. Esquecer a barra no início do path: o servidor inicia, mas a rota nunca responde e você recebe 404.

## Segurança

O estado em uma variável Python se perde quando o servidor para e não é compartilhado entre vários processos do servidor. Para praticar, tudo bem; a persistência vem em outro módulo.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m01/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Primeiro, confira se ela responde `{"status":"ok"}`:

```bash
curl http://127.0.0.1:8000/health
```

Depois adicione GET /products, que retorna a lista de valores do dicionário `products`, e teste com curl e em /docs.

## Resumo

Um decorator por método e path; o método diz ao cliente o que esperar, e o seu código precisa respeitar isso.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Parâmetros de path e conversão de tipos](../path-parameters/README.pt-BR.md)
