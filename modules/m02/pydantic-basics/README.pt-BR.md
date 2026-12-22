# Modelos do Pydantic v2

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Definir modelos do Pydantic v2 com campos tipados e criar instâncias a partir de JSON

## Pré-requisitos

[Ordem de rotas, conflitos e semântica dos métodos](../../m01/route-order-and-methods/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Um modelo do Pydantic é uma classe com campos tipados. Criar uma instância confere e converte os dados, então um objeto que existe é um objeto com dados válidos.

Há três entradas comuns: argumentos nomeados, `model_validate` para um dicionário e `model_validate_json` para um texto JSON. A saída é `model_dump`, que retorna um dicionário, ou `model_dump_json`, que retorna texto.

O FastAPI usa o mesmo mecanismo: lê o corpo JSON, valida com o seu modelo e entrega a instância à função.

## Exemplos

Duas rotas criam um modelo dentro do código, e a terceira recebe um:

O exemplo é o arquivo `inventory-service/steps/m02/examples/pydantic_basics.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Pydantic basics")


class Product(BaseModel):
    sku: str
    name: str
    price_cents: int
    active: bool = True


@app.get("/from-python")
def from_python():
    product = Product(sku="CBL-001", name="USB-C cable 1 m", price_cents=1290)
    return {"type": type(product).__name__, "price": product.price_cents, "data": product.model_dump()}


@app.get("/from-json")
def from_json():
    text = '{"sku": "LMP-001", "name": "Desk lamp", "price_cents": "8990", "active": false}'
    return Product.model_validate_json(text)


@app.post("/products")
def create_product(product: Product):
    return product
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/basic.json`:

```json
{
  "sku": "CBL-002",
  "name": "HDMI cable 2 m",
  "price_cents": 2490
}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn pydantic_basics:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/from-python
curl http://127.0.0.1:8000/from-json
curl -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/basic.json"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"type":"Product","price":1290,"data":{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290,"active":true}}

200 application/json
{"sku":"LMP-001","name":"Desk lamp","price_cents":8990,"active":false}

200 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","price_cents":2490,"active":true}
```

Na segunda resposta, o texto 8990 virou número: por padrão, o Pydantic converte quando o significado é claro. O campo `active` aparece em todas as respostas, porque tem valor padrão.

## Erros comuns

Mudar um campo depois e esperar validação: a atribuição não é conferida por padrão. Usar `dict(...)` ou o antigo método `.dict()` da versão 1: use `model_dump`. Esquecer a anotação de tipo, como em `quantity = 0`: o Pydantic se recusa a criar a classe.

## Segurança

A conversão é prática, mas pode esconder erros do cliente. Para valores em que texto e número não podem se confundir, o Pydantic tem um modo estrito, `Field(strict=True)`.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m02/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Confira se a aplicação responde:

```bash
curl http://127.0.0.1:8000/health
```

Depois abra /docs, expanda POST /products e compare o schema com a classe `NewProduct`. Quais campos são obrigatórios? Adicione `active: bool = True` à classe, reinicie e olhe de novo.

## Resumo

Um modelo transforma dados externos em um objeto com tipos conhecidos, ou os recusa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Tipos de campo e restrições](../field-types-and-constraints/README.pt-BR.md)
