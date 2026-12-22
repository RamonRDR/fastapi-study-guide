# Lendo erros de validação (422)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler a estrutura de um erro 422 e relacionar cada erro à entrada que o causou

## Pré-requisitos

[Filtrando a saída com response_model](../response-model/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

O status 422 significa que o servidor entendeu a requisição, mas os dados quebram uma regra. Por padrão, o corpo tem uma lista chamada `detail`, com um objeto por problema.

Em cada objeto, `type` é um código estável para programas, `loc` é o caminho até o valor, `msg` é um texto para pessoas e `input` é o que foi recebido. Quando há um limite envolvido, ele está em `ctx`.

Leia `loc` da esquerda para a direita: primeiro a origem, que é path, query, header, cookie ou body; depois os nomes dos campos; e, dentro de listas, a posição.

## Exemplos

Uma requisição com erros no path, na query e no corpo:

O exemplo é o arquivo `inventory-service/steps/m02/examples/validation_errors.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Validation errors")


class Item(BaseModel):
    sku: str
    quantity: int = Field(gt=0)


class Order(BaseModel):
    customer: str
    items: list[Item]


@app.post("/stores/{store_id}/orders")
def create_order(store_id: int, order: Order, urgent: bool = False):
    return {"accepted": True}
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/store-order-bad.json`:

```json
{
  "items": [
    {
      "sku": "CBL-001",
      "quantity": "two"
    },
    {
      "sku": "LMP-001",
      "quantity": 0
    }
  ]
}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn validation_errors:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i -X POST http://127.0.0.1:8000/stores/north/orders?urgent=maybe -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/store-order-bad.json"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
422 application/json
{"detail":[{"type":"int_parsing","loc":["path","store_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"north"},{"type":"bool_parsing","loc":["query","urgent"],"msg":"Input should be a valid boolean, unable to interpret input","input":"maybe"},{"type":"missing","loc":["body","customer"],"msg":"Field required","input":{"items":[{"sku":"CBL-001","quantity":"two"},{"sku":"LMP-001","quantity":0}]}},{"type":"int_parsing","loc":["body","items",0,"quantity"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"two"},{"type":"greater_than","loc":["body","items",1,"quantity"],"msg":"Input should be greater than 0","input":0,"ctx":{"gt":0}}]}
```

São cinco problemas de três origens na mesma resposta: a loja, o parâmetro `urgent`, o cliente ausente e uma quantidade em cada item. A função não foi executada.

## Erros comuns

Mostrar `msg` direto para o usuário final: o texto está em inglês e pode mudar entre versões, então traduza a partir do `type`. Olhar só o primeiro item da lista: pode haver outros. Usar 400 em uma rota e 422 em outra para o mesmo tipo de erro: escolha um significado para cada um e mantenha-o na API inteira.

## Segurança

`input` repete o que o cliente enviou. Se um campo pode conter uma senha, essa resposta e seus logs a mostrariam; o módulo sobre erros ensina a controlar o formato.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m02/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Envie a POST /products um corpo com três erros em campos diferentes. Para cada erro, anote `type` e `loc` e encontre no seu código a regra que o produziu.

## Resumo

Em um 422, `loc` diz onde, `type` diz qual regra e `msg` explica.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Filtrando a saída com response_model](../response-model/README.pt-BR.md) · [Próxima: Serialização, aliases e modo JSON](../serialization/README.pt-BR.md)
