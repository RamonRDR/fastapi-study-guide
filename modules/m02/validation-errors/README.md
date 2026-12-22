# Reading Validation Errors (422)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read the structure of a 422 error and map each error to the input that caused it

## Prerequisites

[Filtering Output with response_model](../response-model/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Status 422 means that the server understood the request but the data breaks a rule. By default, the body has a list called `detail`, with one object per problem.

In each object, `type` is a stable code for programs, `loc` is the path to the value, `msg` is a text for people and `input` is what was received. When there is a limit involved, `ctx` has it.

Read `loc` from left to right: first the origin, which is path, query, header, cookie or body; then the field names; and, inside lists, the position.

## Examples

One request with mistakes in the path, in the query and in the body:

The example is the file `inventory-service/steps/m02/examples/validation_errors.py`:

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

The request body is in the file `inventory-service/steps/m02/requests/store-order-bad.json`:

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

Run the example in one terminal:

```bash
python -m uvicorn validation_errors:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i -X POST http://127.0.0.1:8000/stores/north/orders?urgent=maybe -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/store-order-bad.json"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
422 application/json
{"detail":[{"type":"int_parsing","loc":["path","store_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"north"},{"type":"bool_parsing","loc":["query","urgent"],"msg":"Input should be a valid boolean, unable to interpret input","input":"maybe"},{"type":"missing","loc":["body","customer"],"msg":"Field required","input":{"items":[{"sku":"CBL-001","quantity":"two"},{"sku":"LMP-001","quantity":0}]}},{"type":"int_parsing","loc":["body","items",0,"quantity"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"two"},{"type":"greater_than","loc":["body","items",1,"quantity"],"msg":"Input should be greater than 0","input":0,"ctx":{"gt":0}}]}
```

There are five problems from three origins in the same answer: the store, the `urgent` parameter, the missing customer and one quantity in each item. The function did not run.

## Common errors

Showing `msg` directly to end users: it is in English and may change between versions, so translate from `type`. Looking only at the first item of the list: there may be others. Using 400 in one route and 422 in another for the same kind of mistake: choose one meaning for each and keep it in the whole API.

## Safety

`input` repeats what the client sent. If a field can hold a password, this answer and your logs would show it; the module on errors teaches how to control the format.

## Guided activity

Work in the file `inventory-service/steps/m02/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Send to POST /products a body with three mistakes in different fields. For each error, write down `type` and `loc` and find in your code the rule that produced it.

## Summary

In a 422, `loc` says where, `type` says which rule and `msg` explains it.

## Navigation

[Guide](../../../README.md) · [Previous: Filtering Output with response_model](../response-model/README.md) · [Next: Serialization, Aliases and JSON Mode](../serialization/README.md)
