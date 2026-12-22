# Documentando operações

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Adicionar resumos, descrições, tags, exemplos e respostas de erro documentadas

## Pré-requisitos

[Como o FastAPI gera o OpenAPI](../openapi-generation/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Os tipos dizem o formato. O texto diz o significado: o que a operação faz, em que unidade está um valor, quando um erro acontece.

`summary` é um título curto, e a docstring é a descrição, com Markdown. `tags` agrupa as operações. `description` em `Path`, `Query` e `Field` explica cada valor, e `examples` mostra um realista.

`responses` documenta as respostas que o FastAPI não consegue adivinhar, como um 404. Ele só documenta: é o código que precisa retornar de verdade essa resposta nesse formato.

## Exemplos

A rota de produto está documentada, e `/documented` mostra uma parte do resultado:

O exemplo é o arquivo `inventory-service/steps/m09/examples/documenting.py`:

```python
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="Documenting operations", openapi_tags=[{"name": "products", "description": "The catalog."}])


class ProductOut(BaseModel):
    model_config = ConfigDict(json_schema_extra={"examples": [{"sku": "CBL-001", "name": "USB-C cable 1 m"}]})
    sku: str = Field(description="Three letters, a hyphen and three digits.")
    name: str


class ErrorOut(BaseModel):
    detail: str


Sku = Annotated[str, Path(description="The product code.", examples=["CBL-001"])]


@app.get("/products/{sku}", tags=["products"], summary="Read one product", response_description="The product.",
         responses={404: {"model": ErrorOut, "description": "There is no product with this SKU."}})
def read_product(sku: Sku) -> ProductOut:
    """Read the public data of a product.

    The supplier cost is **not** part of the answer.
    """
    if sku != "CBL-001":
        raise HTTPException(404, "Product not found.")
    return ProductOut(sku=sku, name="USB-C cable 1 m")


@app.get("/documented", include_in_schema=False)
def documented():
    operation = app.openapi()["paths"]["/products/{sku}"]["get"]
    return {"tags": operation["tags"], "summary": operation["summary"], "description": operation["description"],
            "responses": {status: answer["description"] for status, answer in operation["responses"].items()}}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn documenting:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/products/CBL-001
curl -i http://127.0.0.1:8000/products/XXX-999
curl http://127.0.0.1:8000/documented
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m"}

404 application/json
{"detail":"Product not found."}

200 application/json
{"tags":["products"],"summary":"Read one product","description":"Read the public data of a product.\n\nThe supplier cost is **not** part of the answer.","responses":{"200":"The product.","404":"There is no product with this SKU.","422":"Validation Error"}}
```

O documento agora tem um título, uma descrição, um grupo e o significado de cada status. O 404 real tem o formato de `ErrorOut`, que era o prometido.

## Erros comuns

Repetir o nome da função como texto: isso não acrescenta nada. Documentar um 404 que o código nunca retorna, ou o contrário: teste os dois juntos. Um exemplo que não passa na validação: copie um que funciona.

## Segurança

Descrições e exemplos são públicos: não escreva nomes internos, dados reais, chaves ou problemas ainda não corrigidos. Uma docstring aparece no documento; comentários com `#` não.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m09/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Em `main.py`, dê a cada rota um summary e uma tag, descreva o SKU com um exemplo e documente o 404 com um modelo. Abra `/docs` e leia como se visse a API pela primeira vez.

## Resumo

Documente o significado, as unidades e os erros, e cumpra a promessa no código.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Como o FastAPI gera o OpenAPI](../openapi-generation/README.pt-BR.md) · [Próxima: Personalizando o documento OpenAPI](../customizing-openapi/README.pt-BR.md)
