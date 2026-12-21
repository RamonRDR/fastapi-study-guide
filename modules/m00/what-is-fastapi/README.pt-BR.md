# O que é o FastAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar o que é o FastAPI, como ele se apoia no Starlette e no Pydantic e onde ele entra em um backend Python

## Pré-requisitos

Python básico (ler funções, dicionários e decorators) e HTTP básico (método, status e corpo JSON). Ainda não é preciso instalar nada.

## Conceitos

O FastAPI é um framework Python para construir APIs web. Você escreve funções comuns, adiciona anotações de tipo, e o FastAPI as usa para ler a requisição, validar os dados, montar a resposta e documentar a API.

Ele se apoia em duas bibliotecas. O Starlette cuida da parte web: rotas, requisições, respostas e middleware. O Pydantic cuida dos dados: confere os tipos e converte entre JSON e objetos Python.

O FastAPI não é um servidor nem um backend completo. Quem executa a aplicação é um servidor ASGI, como o Uvicorn. O banco de dados, o login e o deploy são escolhas suas; este guia cobre os dois primeiros e deixa o deploy para um guia próprio.

## Exemplos

Esta é uma aplicação completa. Por enquanto, só leia; você vai executar uma versão dela mais adiante neste módulo.

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}
```

O decorator diz qual método e qual path a função atende. A função retorna um dicionário, e o FastAPI o transforma em JSON.

## Resultados esperados

Uma requisição GET para /health recebe o status 200 e o corpo JSON `{"status":"ok"}`. A partir do mesmo código, o FastAPI também gera um documento OpenAPI e páginas interativas.

## Erros comuns

Achar que o FastAPI substitui o servidor: sem um servidor ASGI, nada escuta em uma porta. Tratar as anotações de tipo como simples comentários: no FastAPI elas mudam o comportamento, porque definem a validação. Dizer que o framework é rápido e parar por aí: uma consulta lenta continua lenta em qualquer framework.

## Segurança

Esta lição só mostra código. No resto do módulo, todos os exemplos escutam em 127.0.0.1, então só o seu computador consegue acessá-los.

## Atividade guiada

Faça três colunas: Starlette, Pydantic e seu código. Coloque cada tarefa em uma coluna: reconhecer o path /health, rejeitar texto onde se espera um número, decidir que o estoque não pode ser negativo.

## Resumo

O FastAPI liga suas funções Python tipadas ao HTTP, com o Starlette na camada web e o Pydantic nos dados, e um servidor ASGI executa o resultado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Python, ambientes virtuais e dependências fixadas](../python-environment/README.pt-BR.md)
