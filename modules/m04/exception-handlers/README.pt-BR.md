# Handlers de exceção personalizados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Registrar handlers que transformam exceções de domínio em respostas consistentes

## Pré-requisitos

[Lançando HTTPException](../http-exception/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

O código de negócio deve lançar suas próprias exceções, que descrevem o problema e não falam de HTTP. Um handler de exceção as traduz em uma resposta, em um lugar só.

`@app.exception_handler(InventoryError)` registra a tradução para essa classe e para suas subclasses. Aqui, cada subclasse carrega o status que combina com ela.

O FastAPI escolhe o handler da classe mais próxima. Se existe um para `NotEnoughStock` e outro para `InventoryError`, vence o mais específico.

## Exemplos

A função `take` não conhece HTTP, e a rota não tem `try`:

O exemplo é o arquivo `inventory-service/steps/m04/examples/exception_handlers.py`:

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI(title="Exception handlers")


class InventoryError(Exception):
    status_code = 400


class ProductNotFound(InventoryError):
    status_code = 404


class NotEnoughStock(InventoryError):
    status_code = 409


@app.exception_handler(InventoryError)
async def inventory_error(request: Request, exc: InventoryError):
    return JSONResponse({"error": type(exc).__name__, "message": str(exc)}, status_code=exc.status_code)


def take(sku: str, quantity: int) -> int:
    if quantity < 1:
        raise InventoryError("The quantity must be positive.")
    stock = {"CBL-001": 5}
    if sku not in stock:
        raise ProductNotFound(f"No product has the SKU {sku}.")
    if quantity > stock[sku]:
        raise NotEnoughStock(f"Only {stock[sku]} left.")
    return stock[sku] - quantity


@app.post("/products/{sku}/take")
def take_product(sku: str, quantity: int):
    return {"left": take(sku, quantity)}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn exception_handlers:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -X POST "http://127.0.0.1:8000/products/CBL-001/take?quantity=2"
curl -i -X POST "http://127.0.0.1:8000/products/CBL-001/take?quantity=9"
curl -i -X POST "http://127.0.0.1:8000/products/ZZZ-999/take?quantity=1"
curl -i -X POST "http://127.0.0.1:8000/products/CBL-001/take?quantity=-2"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"left":3}

409 application/json
{"error":"NotEnoughStock","message":"Only 5 left."}

404 application/json
{"error":"ProductNotFound","message":"No product has the SKU ZZZ-999."}

400 application/json
{"error":"InventoryError","message":"The quantity must be positive."}
```

As três falhas vieram de exceções diferentes e saíram com o mesmo formato, por um único handler. A quantidade negativa usou a classe base e o status dela, 400.

## Erros comuns

Repetir `try` e `except` em cada rota: é para isso que serve o handler. Esquecer de retornar uma resposta no handler: o cliente recebe 500. Uma exceção que sai de uma tarefa executada depois da resposta: o cliente já recebeu a resposta, e nenhum handler consegue mudá-la.

## Segurança

`str(exc)` vai para o cliente, então a mensagem dessas exceções é um texto público. Exceções de bibliotecas podem conter caminhos e consultas: nunca envie o texto delas.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m04/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Crie `InventoryError`, `ProductNotFound` e `DuplicateSku`, e um handler para a classe base. Substitua as duas `HTTPException` da lição anterior e confirme que os status continuam iguais.

## Resumo

Seu código lança exceções do domínio, e um handler as transforma em HTTP.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Lançando HTTPException](../http-exception/README.pt-BR.md) · [Próxima: Um contrato de erro consistente](../error-contract/README.pt-BR.md)
