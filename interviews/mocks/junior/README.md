# Junior Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Complete a 30-minute Junior mock interview and self-assess with its rubric

## How to do the interview

One person is the interviewer and the other is the candidate. The interviewer opens this page and shares only the task and the code of each part, never the section for the interviewer. Use a clock and stop each part at its time, even if it is not complete. Alone, record yourself and read the last section only at the end.

## Schedule

| Part | Minutes | Points |
| --- | --- | --- |
| Introduction | 3 | 4 |
| Technical questions | 10 | 18 |
| Code review | 10 | 10 |
| Design | 5 | 6 |
| Your questions | 2 | 2 |
| Total | 30 | 40 |

## 1. Introduction

Present yourself and one API that you built, in your studies or at work. Say what it does, what was your part and what you learned.

## 2. Technical questions

Ask one question at a time. Use the follow-up question when there is time left. The sample answers and the criteria are in the page of technical questions.

- 2. How does FastAPI decide whether a parameter comes from the path, the query string or the body?
- 3. When does an API answer 404, 409 and 422? Give an example of each one.
- 6. What is a dependency in FastAPI, and why not simply call the function inside the route?

[Technical Interview Questions](../../questions/README.md)

## 3. Code review

Read this code aloud and say what you would change, starting with the most important problem. The imports were left out.

```python
products = [{"sku": "CBL-001", "name": "Cable", "cost_cents": 700}]


@app.post("/products")
def create_product(product: dict):
    products.append(product)
    return product


@app.get("/products/{sku}")
def read_product(sku: str):
    for product in products:
        if product["sku"] == sku:
            return product
    return {"error": "not found"}
```

## 4. Design

The store wants to register the suppliers of each product. Say which operations you would create, with the address, the method, the body and the status of each answer.

## 5. Your questions

Prepare two questions about the team, the tests, the publication of changes or the first months of work.

## For the interviewer: criteria

Give each criterion 0 points when it did not appear, 1 when it appeared after help or without a reason, and 2 when the candidate explained it alone. For the technical questions, use the three criteria of each one, in the linked page.

Each sample answer is one good answer, not the only one. Give the points by the criteria, and accept another solution with a good reason. The stories and the numbers are examples: the candidate tells their own.

### 1. Introduction

- Explains the API in simple words, within the time
- Separates the own work from the work of others

**Sample answer:**

- I am studying back-end development. My main project is a small API, in FastAPI, that controls the stock of a shop: it lists the products, registers new ones and changes the quantities.
- I did it with a colleague. My colleague made the tables, and I wrote the operations, the validation of the input and the tests.
- I learned to test the errors too. My first version accepted a negative quantity, and a test showed it. Now the model refuses it with 422.

### 3. Code review

- The body is a dict without validation: a product without `sku` is saved and later causes an error 500
- A product that does not exist is answered with 200 instead of 404
- The creation answers 200, instead of 201 with `Location`
- The same SKU can be created twice, instead of 409
- The answer shows the cost of the product; an output model would hide it

**Sample answer:**

- The most important problem is the input: `product: dict` accepts any JSON object. A product without `sku` is saved, and later `product["sku"]` raises `KeyError`, so reading other products answers 500. I would create a model `ProductIn` with the required fields, their limits and `extra="forbid"`.
- Then the answer shows `cost_cents`, which is internal. I would use an output model without the cost, `ProductOut`, as the return type of the two operations.
- A product that does not exist is answered with 200 and an error in the body, so the client thinks that it worked. I would use `raise HTTPException(404, "Product not found.")`.
- In the creation, I would answer 201 with `Location: /products/{sku}`, and 409 when the SKU already exists. Today the second product with the same SKU is saved, but nobody can read it.
- Last, the list lives in the memory of the process: the products disappear when it restarts. That is enough for an exercise; a real API needs a database, with a unique constraint on the SKU.

### 4. Design

- Uses nouns in the addresses and the right methods
- Gives the status of the success and of at least two errors
- Defines which fields are required and their limits

**Sample answer:**

- I assume that one supplier can sell many products and one product can have many suppliers. So I would register the supplier once, and then link it to each product.
- `POST /suppliers` with `{"code": "ACM", "name": "Acme Cables"}` answers 201 with `Location: /suppliers/ACM`. The two fields are required: the code has three capital letters and the name has 1 to 80 characters. An invalid body gets 422 and a repeated code gets 409.
- `GET /products/{sku}/suppliers` answers 200 with the list, which can be empty, and 404 when the product does not exist.
- `PUT /products/{sku}/suppliers/{code}` creates the link, without a body, and answers 204. I chose PUT because the client knows the address and can repeat the request without creating a second link. A product or a supplier that does not exist gets 404.
- `DELETE /products/{sku}/suppliers/{code}` removes only the link and answers 204, or 404 when there is no link. The supplier continues registered.

### 5. Your questions

- Asks questions that show interest in how the team works

**Sample answer:**

- What would a good first month look like for the person in this job, and who would review my code?
- Which tests run before a change reaches production, and what do you do when one of them fails?
- These questions are good because the answers show how the team works, and are not on the site of the company.

## Evaluation

Add the points and write one thing that went well and one to practice. With less than half of the points, study the lessons of the weakest part. Between half and 80%, repeat the interview in some days, with another person. Above 80%, try the next level or a new topic. The maximum here is 40 points. People give the points: no program and no AI evaluates the interview, and the total does not predict the result of a real one.

## Navigation

[Guide](../../../README.md) · [Previous: Technical Interview Questions](../../questions/README.md) · [Next: Mid-level Mock Interview](../mid/README.md)
