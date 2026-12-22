# Revisando uma mudança de contrato

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar dois documentos OpenAPI e classificar cada mudança como compatível ou quebra de contrato

## Pré-requisitos

[Personalizando o documento OpenAPI](../customizing-openapi/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma mudança é compatível quando os clientes que existem hoje continuam funcionando sem mudar nada. Ela é incompatível quando algum deles para.

No que o cliente envia, pedir mais quebra: um parâmetro obrigatório novo, um limite menor. No que o cliente recebe, dar menos quebra: um campo removido, outro tipo, outra unidade. Adicionar um parâmetro opcional, um campo na resposta ou uma operação é normalmente compatível.

Algumas mudanças não aparecem no documento: outra ordem, outro significado, um status que agora acontece. Uma ferramenta encontra o primeiro grupo, e uma pessoa revisa o segundo.

## Exemplos

O exemplo tem duas versões de uma API e uma função pequena que compara os documentos delas:

O exemplo é o arquivo `inventory-service/steps/m09/examples/contract_review.py`:

```python
from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel

old, new = FastAPI(version="1.0.0"), FastAPI(version="1.1.0")


class OldProduct(BaseModel):
    sku: str
    price: float


class NewProduct(BaseModel):
    sku: str
    price_cents: int
    currency: str = "BRL"


@old.get("/products", operation_id="list")
def old_list(limit: int = 20) -> list[OldProduct]: ...


@old.delete("/products", operation_id="clear")
def old_clear(): ...


@new.get("/products", operation_id="list")
def new_list(warehouse: str, limit: int = 20, offset: Annotated[int, Query()] = 0) -> list[NewProduct]: ...


@new.get("/warehouses", operation_id="warehouses")
def new_warehouses() -> list[str]: ...


def operations(document):
    return {f"{method.upper()} {path}": operation
            for path, methods in document["paths"].items() for method, operation in methods.items()}


def answer_fields(document, operation):
    schema = operation["responses"]["200"]["content"]["application/json"]["schema"]
    name = schema.get("items", schema).get("$ref", "").rpartition("/")[2]
    return set(document["components"]["schemas"][name]["properties"]) if name else set()


def review(before, after):
    """Return each change with True for compatible and False for breaking."""
    was, now = operations(before), operations(after)
    changes = [(f"{name}: operation removed", False) for name in was.keys() - now.keys()]
    changes += [(f"{name}: operation added", True) for name in now.keys() - was.keys()]
    for name in was.keys() & now.keys():
        old_parameters = {p["name"]: p["required"] for p in was[name].get("parameters", [])}
        new_parameters = {p["name"]: p["required"] for p in now[name].get("parameters", [])}
        changes += [(f"{name}: parameter {p} removed", False) for p in old_parameters.keys() - new_parameters.keys()]
        for parameter, required in new_parameters.items():
            if required and not old_parameters.get(parameter, False):
                changes.append((f"{name}: parameter {parameter} is now required", False))
            elif parameter not in old_parameters:
                changes.append((f"{name}: optional parameter {parameter} added", True))
        old_fields, new_fields = answer_fields(before, was[name]), answer_fields(after, now[name])
        changes += [(f"{name}: field {field} removed", False) for field in old_fields - new_fields]
        changes += [(f"{name}: field {field} added", True) for field in new_fields - old_fields]
    return sorted(changes)


app = FastAPI(title="Contract review")


@app.get("/review")
def show_review():
    changes = review(old.openapi(), new.openapi())
    return {"breaking": [text for text, compatible in changes if not compatible],
            "compatible": [text for text, compatible in changes if compatible]}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn contract_review:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/review
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"breaking":["DELETE /products: operation removed","GET /products: field price removed","GET /products: parameter warehouse is now required"],"compatible":["GET /products: field currency added","GET /products: field price_cents added","GET /products: optional parameter offset added","GET /warehouses: operation added"]}
```

Há três mudanças incompatíveis e quatro compatíveis. A troca de `price` por `price_cents` aparece como um campo removido e outro adicionado: para quem lê `price`, quebrou. Esta função pequena compara operações, parâmetros e os nomes dos campos; ela não vê tipos nem limites.

## Erros comuns

Pensar que adicionar é sempre compatível: um valor novo em um enum surpreende quem trata cada valor. Mudar o tipo de um campo e manter o nome: isso é incompatível, e esta função não vê. Revisar só o código: peça a comparação do documento em cada revisão.

## Segurança

Remover um campo que vazava um segredo é incompatível e deve ser feito imediatamente. A segurança vem antes da compatibilidade; depois avise os clientes.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m09/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

A sua próxima mudança é trocar `price` em float por `price_cents` em inteiro. Escreva se ela é compatível, quem ela afeta e quais dois passos evitariam quebrar alguém. As próximas lições aplicam essa decisão.

## Resumo

Pedir mais ou dar menos quebra clientes; compare os dois documentos antes de decidir.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Personalizando o documento OpenAPI](../customizing-openapi/README.pt-BR.md) · [Próxima: Estratégias de versionamento de API](../versioning-strategies/README.pt-BR.md)
