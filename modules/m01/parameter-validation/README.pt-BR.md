# Validando parâmetros com Path e Query

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Adicionar restrições, aliases e descrições a parâmetros com Path e Query

## Pré-requisitos

[Parâmetros de query, valores padrão e opcionais](../query-parameters/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Um tipo diz que o valor é um número; não diz quais números fazem sentido. `Path` e `Query` acrescentam regras: `ge` e `le` para limites, `min_length` e `max_length` para textos e `pattern` para uma expressão regular.

As regras ficam dentro de `Annotated`, junto do tipo, e o valor padrão fica fora, depois do sinal de igual. O argumento continua sendo um argumento Python comum.

`alias` muda o nome público, o que ajuda quando o nome não é válido em Python, como max-price. `description` vai para a documentação. Um tipo lista com `Query()` aceita o mesmo parâmetro várias vezes.

## Exemplos

Um formato de código no path, um número com limites, um alias e um parâmetro repetido:

O exemplo é o arquivo `inventory-service/steps/m01/examples/parameter_validation.py`:

```python
from typing import Annotated

from fastapi import FastAPI, Path, Query

app = FastAPI(title="Parameter validation")


@app.get("/products/{sku}")
def read_product(
    sku: Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$", description="Three letters, a hyphen and three digits.")],
):
    return {"sku": sku}


@app.get("/products")
def list_products(
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
    max_price: Annotated[int | None, Query(alias="max-price", ge=0, description="Price in cents.")] = None,
    tag: Annotated[list[str] | None, Query()] = None,
):
    return {"limit": limit, "maxPrice": max_price, "tags": tag or []}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn parameter_validation:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/products/CBL-001
curl -i http://127.0.0.1:8000/products/cbl-1
curl "http://127.0.0.1:8000/products?limit=5&max-price=2000&tag=new&tag=usb"
curl -i "http://127.0.0.1:8000/products?limit=500"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"sku":"CBL-001"}

422 application/json
{"detail":[{"type":"string_pattern_mismatch","loc":["path","sku"],"msg":"String should match pattern '^[A-Z]{3}-[0-9]{3}$'","input":"cbl-1","ctx":{"pattern":"^[A-Z]{3}-[0-9]{3}$"}}]}

200 application/json
{"limit":5,"maxPrice":2000,"tags":["new","usb"]}

422 application/json
{"detail":[{"type":"less_than_equal","loc":["query","limit"],"msg":"Input should be less than or equal to 50","input":"500","ctx":{"le":50}}]}
```

O SKU inválido e o limite de 500 foram recusados antes de a função ser executada. O erro traz em `ctx` a regra que falhou. O parâmetro `tag`, enviado duas vezes, chegou como lista.

## Erros comuns

Esquecer o `Query()` em um tipo lista: o FastAPI espera um corpo de requisição em vez da query. Escrever o valor padrão dentro de `Query` ao usar `Annotated`: o FastAPI se recusa a iniciar. Um pattern sem as marcas de início e fim: textos maiores que contêm o formato são aceitos.

## Segurança

Sempre limite quantos itens um cliente pode pedir: sem um máximo, uma requisição pode pedir tudo. Validar o formato não diz que o cliente pode ver o produto; isso é autorização, assunto de outro módulo.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m01/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Limite `limit` a valores de 1 a 50 e aplique o pattern do SKU em GET /products/{sku}. Como outras rotas vão usá-lo, crie um alias, `Sku = Annotated[str, Path(...)]`, e use-o como tipo do argumento.

## Resumo

Coloque as regras em `Annotated` com `Path` ou `Query`, e valores inválidos nunca chegam à sua função.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Parâmetros de query, valores padrão e opcionais](../query-parameters/README.pt-BR.md) · [Próxima: Recebendo um corpo de requisição](../request-body-basics/README.pt-BR.md)
