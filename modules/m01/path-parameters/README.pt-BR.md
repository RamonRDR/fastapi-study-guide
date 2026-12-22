# Parâmetros de path e conversão de tipos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Declarar parâmetros de path tipados e observar a conversão e a validação automáticas

## Pré-requisitos

[Path operations e métodos HTTP](../path-operations/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Um parâmetro de path é uma parte variável do path, escrita entre chaves. A função o recebe em um argumento com o mesmo nome.

A anotação de tipo decide o que acontece com o texto da URL. Com `int`, o FastAPI o converte em número antes de chamar sua função. Se a conversão for impossível, a função não é executada, e o cliente recebe 422 com o motivo.

Um `Enum` limita o parâmetro a uma lista de valores, que também aparecem na documentação. O conversor `:path` aceita barras, para valores como um nome de arquivo com pastas.

## Exemplos

As três rotas mostram um número, uma lista fixa de opções e um valor com barras.

O exemplo é o arquivo `inventory-service/steps/m01/examples/path_parameters.py`:

```python
from enum import Enum

from fastapi import FastAPI

app = FastAPI(title="Path parameters")


class Category(str, Enum):
    cables = "cables"
    lighting = "lighting"


@app.get("/products/{product_id}")
def read_product(product_id: int):
    return {"productId": product_id, "next": product_id + 1}


@app.get("/categories/{category}")
def read_category(category: Category):
    return {"category": category, "isLighting": category is Category.lighting}


@app.get("/files/{file_path:path}")
def read_file_name(file_path: str):
    return {"filePath": file_path}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn path_parameters:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/products/7
curl -i http://127.0.0.1:8000/products/abc
curl http://127.0.0.1:8000/categories/lighting
curl -i http://127.0.0.1:8000/categories/food
curl http://127.0.0.1:8000/files/manuals/lamp.pdf
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"productId":7,"next":8}

422 application/json
{"detail":[{"type":"int_parsing","loc":["path","product_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"abc"}]}

200 application/json
{"category":"lighting","isLighting":true}

422 application/json
{"detail":[{"type":"enum","loc":["path","category"],"msg":"Input should be 'cables' or 'lighting'","input":"food","ctx":{"expected":"'cables' or 'lighting'"}}]}

200 application/json
{"filePath":"manuals/lamp.pdf"}
```

O valor 7 chegou como inteiro, porque o código conseguiu somar 1 a ele. Nas respostas 422, `loc` diz onde está o problema, `msg` o explica e `input` repete o que foi enviado.

## Erros comuns

Nomes diferentes no path e na função: o FastAPI trata o argumento como parâmetro de query, e o valor do path se perde. Falta da anotação de tipo: o valor continua texto, e somar 1 falha. Esperar 404 para abc: o path foi reconhecido, e o valor é que era inválido.

## Segurança

Um valor com barras pode conter partes como dois pontos seguidos. Este exemplo só devolve o texto; nunca abra um arquivo com um caminho que veio do cliente sem conferi-lo.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m01/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Adicione GET /products/{sku}, com `sku: str`, que retorna `products[sku]`. Peça CBL-001. Depois peça ZZZ-999, leia o KeyError no terminal do servidor e pense em qual status o cliente deveria ter recebido. Você vai corrigir isso ainda neste módulo.

## Resumo

Chaves no path, o mesmo nome na função e uma anotação de tipo: o FastAPI converte o valor ou responde 422.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Path operations e métodos HTTP](../path-operations/README.pt-BR.md) · [Próxima: Parâmetros de query, valores padrão e opcionais](../query-parameters/README.pt-BR.md)
