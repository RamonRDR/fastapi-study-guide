# Lifespan: inicialização e encerramento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Abrir e fechar recursos compartilhados com o context manager de lifespan

## Pré-requisitos

[Configurações e variáveis de ambiente](../settings/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Alguns recursos são criados uma vez e usados por todas as requisições: um conjunto de conexões, um arquivo carregado, um cliente de outra API. Criá-los a cada requisição seria lento; criá-los na importação do arquivo faz testes e ferramentas pagarem por isso também.

O `lifespan` é um context manager assíncrono. O que vem antes do `yield` é executado uma vez, antes da primeira requisição; o que vem depois é executado quando o servidor para.

`app.state` guarda o que foi criado. As rotas chegam até ele por `request.app.state`, de preferência dentro de uma dependência.

## Exemplos

Os produtos são carregados na inicialização e liberados no encerramento:

O exemplo é o arquivo `inventory-service/steps/m03/examples/lifespan.py`:

```python
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("startup: loading products")
    app.state.products = {"CBL-001": 120}
    yield
    app.state.products.clear()
    print("shutdown: products released")


app = FastAPI(title="Lifespan", lifespan=lifespan)


@app.get("/products/{sku}")
def read_product(sku: str, request: Request):
    return {"sku": sku, "quantity": request.app.state.products.get(sku)}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn lifespan:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/products/CBL-001
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"sku":"CBL-001","quantity":120}
```

Pare o servidor com Ctrl+C e olhe o terminal dele. As duas mensagens do exemplo ficam em volta da vida do servidor:

```text
INFO:     Waiting for application startup.
startup: loading products
INFO:     Application startup complete.
...
INFO:     Waiting for application shutdown.
shutdown: products released
INFO:     Application shutdown complete.
```

## Erros comuns

Esquecer de passar `lifespan=lifespan` ao criar a aplicação: nada é executado e `app.state.products` não existe. Criar uma sessão ou um usuário no lifespan e dividi-lo entre requisições: isso pertence a uma dependência com `yield`. Misturar o lifespan com as antigas funções `on_event`: use só o lifespan.

## Segurança

Se a inicialização falha, o serviço não inicia, e isso é bom: é melhor do que responder com metade dos recursos. Não escreva endereços de conexão com senhas nas mensagens de inicialização.

## Atividade guiada

Trabalhe na pasta `inventory-service/steps/m03/start/inventory`, que você criou na atividade da lição sobre routers. Execute a aplicação com este comando e reinicie-a depois de cada mudança:

```bash
python -m uvicorn inventory.main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Crie uma classe `ProductRepository`, que recebe os produtos e guarda o dicionário. Monte-a no lifespan, guarde-a em `app.state.repository` e escreva uma dependência `get_repository` que a retorna.

## Resumo

Antes do `yield`, prepare o que todos compartilham; depois dele, libere; tudo que é de uma requisição só fica nas dependências.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Configurações e variáveis de ambiente](../settings/README.pt-BR.md) · [Próxima: Separando rotas, serviços e repositórios](../service-layer/README.pt-BR.md)
