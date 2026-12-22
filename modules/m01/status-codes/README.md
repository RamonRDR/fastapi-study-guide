# Choosing Status Codes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Set the success status code of each path operation and use the status helpers

## Prerequisites

[Receiving a Request Body](../request-body-basics/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Without instructions, FastAPI answers 200 when the function ends normally. The argument `status_code` of the decorator changes that success status, and it also goes to the documentation.

Choose the one that describes what happened. 200: here is the answer. 201: something was created. 202: the request was accepted, and the work is not finished. 204: it worked, and there is no body.

The `fastapi.status` module has names such as `HTTP_201_CREATED`. They are the same numbers, but the editor completes them and the reader does not need to remember the meaning.

## Examples

Creation, a request accepted for later and a removal without a body:

The example is the file `inventory-service/steps/m01/examples/status_codes.py`:

```python
from fastapi import FastAPI, status

app = FastAPI(title="Status codes")
tasks = {1: "Count the cables"}


@app.get("/tasks")
def list_tasks():
    return tasks


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task():
    task_id = max(tasks, default=0) + 1
    tasks[task_id] = "New task"
    return {"id": task_id, "title": tasks[task_id]}


@app.post("/reports", status_code=status.HTTP_202_ACCEPTED)
def request_report():
    return {"message": "The report was requested."}


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    tasks.pop(task_id, None)
```

Run the example in one terminal:

```bash
python -m uvicorn status_codes:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i -X POST http://127.0.0.1:8000/tasks
curl -i -X POST http://127.0.0.1:8000/reports
curl -i -X DELETE http://127.0.0.1:8000/tasks/1
curl http://127.0.0.1:8000/tasks
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
201 application/json
{"id":2,"title":"New task"}

202 application/json
{"message":"The report was requested."}

204 application/json

200 application/json
{"2":"New task"}
```

The DELETE answer has status 204 and nothing after the headers. The final list shows that task 1 is gone and task 2 stayed.

## Common errors

Answering 200 with an error message in the body: clients look at the status first. Returning content with 204: that status does not allow a body. Putting `status_code` in the function instead of the decorator: it becomes a query parameter.

## Safety

A 202 promises work that has not happened yet. Return it only if the work was really recorded; otherwise the client trusts something that will be lost.

## Guided activity

Work in the file `inventory-service/steps/m01/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Make POST /products answer 201. Add DELETE /products/{sku} with 204, which removes the product, and PUT /products/{sku}, which replaces its data with a `ProductData` body and answers 200.

## Summary

The success status belongs in the decorator: 201 for creation, 202 for accepted work and 204 for no body.

## Navigation

[Guide](../../../README.md) · [Previous: Receiving a Request Body](../request-body-basics/README.md) · [Next: Reading Headers and Cookies](../headers-and-cookies/README.md)
