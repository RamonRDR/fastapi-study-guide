# Personalizando o documento OpenAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Personalizar metadados, servers e o schema sem quebrar a geração

## Pré-requisitos

[Documentando operações](../documenting-operations/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

A maior parte da customização é feita nos argumentos de `FastAPI`: `title`, `version`, `summary`, `license_info`, `servers` e `openapi_tags`. `version` é a versão da sua API, não a do FastAPI.

O `operationId` é o nome que clientes gerados dão às funções deles. O padrão é longo; `generate_unique_id_function` permite um curto. Cada um precisa ser único, e mudá-lo depois quebra quem gerou um cliente.

Para o resto, substitua `app.openapi` por uma função que chama `get_openapi`, muda o resultado e o guarda. Nomes criados por você começam com `x-`, como o padrão exige.

## Exemplos

O exemplo define os dados da API, um `operationId` curto e uma extensão:

O exemplo é o arquivo `inventory-service/steps/m09/examples/customizing.py`:

```python
from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
from fastapi.routing import APIRoute


def operation_id(route: APIRoute) -> str:
    return route.name  # Generated clients use this name for their functions.


app = FastAPI(
    title="Inventory API",
    version="2.1.0",
    summary="Stock of a fictional store.",
    license_info={"name": "MIT", "identifier": "MIT"},
    servers=[{"url": "http://127.0.0.1:8000", "description": "Local practice"}],
    generate_unique_id_function=operation_id,
)


@app.get("/stock")
def read_stock() -> dict[str, int]:
    return {"CBL-001": 120}


def custom_openapi():
    if not app.openapi_schema:
        document = get_openapi(title=app.title, version=app.version, summary=app.summary, routes=app.routes,
                               license_info=app.license_info, servers=app.servers)
        document["info"]["x-audience"] = "internal"
        app.openapi_schema = document
    return app.openapi_schema


app.openapi = custom_openapi
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn customizing:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/openapi.json
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"openapi":"3.1.0","info":{"title":"Inventory API","summary":"Stock of a fictional store.","license":{"name":"MIT","identifier":"MIT"},"version":"2.1.0","x-audience":"internal"},"servers":[{"url":"http://127.0.0.1:8000","description":"Local practice"}],"paths":{"/stock":{"get":{"summary":"Read Stock","operationId":"read_stock","responses":{"200":{"description":"Successful Response","content":{"application/json":{"schema":{"additionalProperties":{"type":"integer"},"type":"object","title":"Response Read Stock"}}}}}}}}}
```

O documento completo é curto porque há uma só rota. Veja `read_stock` como `operationId`, a lista `servers` e `x-audience` dentro de `info`.

## Erros comuns

Editar o documento sem partir de `get_openapi`: rotas novas param de aparecer. Criá-lo a cada requisição: guarde-o em `app.openapi_schema`. Duas funções com o mesmo nome em arquivos diferentes: o `operationId` se repete, e o FastAPI dá um aviso.

## Segurança

`servers` é público: não coloque endereços internos ali. O botão Try it out envia requisições reais ao servidor escolhido, então um endereço de produção na documentação merece atenção.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m09/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Adicione a `main.py` o summary, os servers e uma função que usa o nome da rota como `operationId`. Confirme em `/openapi.json` que toda rota recebeu um nome curto e único.

## Resumo

Use primeiro os argumentos, depois uma função sobre `get_openapi`, e mantenha os nomes estáveis.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Documentando operações](../documenting-operations/README.pt-BR.md) · [Próxima: Revisando uma mudança de contrato](../contract-review/README.pt-BR.md)
