# Subdependências, cache e aliases com Annotated

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encadear subdependências e reutilizá-las com aliases de Annotated

## Pré-requisitos

[Dependências de classe e dependências com yield](../class-and-yield-dependencies/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma dependência pode declarar suas próprias dependências. O FastAPI monta a cadeia e a resolve de dentro para fora.

Em uma requisição, cada dependência é executada uma vez só, mesmo que várias outras a peçam; o resultado é reaproveitado. Na requisição seguinte, ela é executada de novo. Se você precisa de uma chamada nova a cada vez, existe `Depends(..., use_cache=False)`.

`Annotated` permite dar um nome à declaração inteira, como `Language`. As rotas ficam curtas, e uma mudança na dependência acontece em um lugar só.

## Exemplos

A rota precisa da saudação e do idioma, e a saudação também precisa do idioma:

O exemplo é o arquivo `inventory-service/steps/m03/examples/sub_dependencies.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, Header

app = FastAPI(title="Sub-dependencies")
calls = {"language": 0}


def get_language(accept_language: Annotated[str, Header()] = "en") -> str:
    calls["language"] += 1
    return "pt" if accept_language.lower().startswith("pt") else "en"


Language = Annotated[str, Depends(get_language)]


def get_greeting(language: Language) -> str:
    return {"pt": "Olá", "en": "Hello"}[language]


Greeting = Annotated[str, Depends(get_greeting)]


@app.get("/welcome")
def welcome(greeting: Greeting, language: Language):
    return {"greeting": greeting, "language": language, "languageCalls": calls["language"]}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn sub_dependencies:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/welcome -H "Accept-Language: pt-BR"
curl http://127.0.0.1:8000/welcome
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"greeting":"Olá","language":"pt","languageCalls":1}

200 application/json
{"greeting":"Hello","language":"en","languageCalls":2}
```

O contador subiu um em cada requisição, e não dois, embora dois lugares tenham pedido o idioma.

## Erros comuns

Achar que o cache dura entre requisições: ele vale só para a atual; para guardar algo por mais tempo, use o lifespan, ainda neste módulo. Uma cadeia com muitos níveis: fica difícil saber de onde vem um valor. Duas dependências que dependem uma da outra: o código nem carrega.

## Segurança

Ordene a cadeia para que a conferência venha antes do trabalho: uma dependência que lê dados privados deve depender daquela que identifica o usuário.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m03/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Crie o alias `PageOptions = Annotated[Page, Depends()]` e use-o na rota. Depois crie uma dependência `get_product(sku: Sku)`, que encontra o produto ou responde 404, e use-a em GET /products/{sku}.

## Resumo

Dependências formam uma cadeia, cada uma é executada uma vez por requisição, e `Annotated` dá nomes curtos a elas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Dependências de classe e dependências com yield](../class-and-yield-dependencies/README.pt-BR.md) · [Próxima: Organizando com APIRouter](../routers/README.pt-BR.md)
