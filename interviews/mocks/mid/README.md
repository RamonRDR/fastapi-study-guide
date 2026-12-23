# Mid-level Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Complete a 45-minute Mid-level mock interview and self-assess with its rubric

## How to do the interview

One person is the interviewer and the other is the candidate. The interviewer opens this page and shares only the task and the code of each part, never the section for the interviewer. Use a clock and stop each part at its time, even if it is not complete. Alone, record yourself and read the last section only at the end.

## Schedule

| Part | Minutes | Points |
| --- | --- | --- |
| Introduction | 3 | 4 |
| Technical questions | 12 | 18 |
| Code review | 12 | 10 |
| Design | 14 | 8 |
| Your questions | 4 | 2 |
| Total | 45 | 42 |

## 1. Introduction

Present yourself and describe a technical decision that you made in an API. Say which options you had and what the result was.

## 2. Technical questions

Ask one question at a time. Use the follow-up question when there is time left. The sample answers and the criteria are in the page of technical questions.

- 9. When do you write a route with async def, and when with def?
- 12. Describe the path of a login with a JWT, from the password to a protected route.
- 13. How do you test an API that uses a database and authentication?

[Technical Interview Questions](../../questions/README.md)

## 3. Code review

This code is in a pull request. Say what must change before the merge and what can wait. `engine` is a SQLAlchemy engine, and the imports were left out.

```python
session = Session(engine)


@app.get("/products")
async def list_products(q: str = ""):
    rows = session.execute(text(f"SELECT sku, name FROM product WHERE name LIKE '%{q}%'"))
    return [dict(row._mapping) for row in rows]


@app.delete("/products/{sku}")
def delete_product(sku: str, authorization: Annotated[str, Header()]):
    jwt.decode(authorization.removeprefix("Bearer "), options={"verify_signature": False})
    session.execute(text("DELETE FROM product WHERE sku = :sku"), {"sku": sku})
    session.commit()
```

## 4. Design

A customer reserves units for 15 minutes before the payment. Design the operations and the tables. Say what happens when the time ends and when two customers want the last unit.

## 5. Your questions

Prepare two questions about the team, the tests, the publication of changes or the first months of work.

## For the interviewer: criteria

Give each criterion 0 points when it did not appear, 1 when it appeared after help or without a reason, and 2 when the candidate explained it alone. For the technical questions, use the three criteria of each one, in the linked page.

Each sample answer is one good answer, not the only one. Give the points by the criteria, and accept another solution with a good reason. The stories and the numbers are examples: the candidate tells their own.

### 1. Introduction

- Compares at least two options
- Gives a result, even when it was not good

**Sample answer:**

- I work with back-end, and my last project was an order API in FastAPI. The report of the month took 40 seconds, and the gateway stopped the request at 30.
- We had two options. One was to increase the time limit: it was fast to do, but it kept a connection busy and the report would grow. The other was to answer 202 and create the report in a separate worker: it was more work, with a queue and one more operation to read the status.
- I proposed the second one, and the errors of time stopped. But we published it without an alert for the queue, and one day the worker stopped for two hours before a customer told us. Today I would create the alert together with the worker.

### 3. Code review

- The text of the user goes into the SQL: injection. Use a parameter
- The signature of the token is not verified, so anyone can delete a product
- One session is shared by all the requests
- `async def` with a blocking query stops the event loop
- The deletion of a product that does not exist answers 200, instead of 404, and the list has no limit

**Sample answer:**

- Two problems block the merge because anyone can use them. In the list, `q` goes into the SQL text, so a quote changes the query. I would write `WHERE name LIKE :pattern` and send `{"pattern": f"%{q}%"}` as a parameter.
- In the deletion, `verify_signature: False` accepts a token that anyone wrote. I would call `jwt.decode(token, key, algorithms=["HS256"])`, require the expiration, answer 401 to an invalid token, and then check the permission to delete, with 403.
- The shared `session` also blocks the merge. A session is not safe for simultaneous requests: one request can commit or cancel the work of another. I would create one session for each request in a dependency with `yield`.
- `async def` with a synchronous query stops the event loop, and all the requests wait. The correction is small, so I would ask for it now: use `def`, and FastAPI runs the function in a thread.
- Two things can wait for the next pull request, with an issue registered: 404 when `rowcount` is 0 in the deletion, and pagination with a maximum in the list. If the table is already large, the limit cannot wait.
- With the corrections I would ask for tests: a search with a quote, a token signed with another key and a user without permission.

### 4. Design

- Separates the reservation from the product, with a status and an expiration
- Lets the database decide who receives the last unit
- Does not count an expired reservation, even if the cleaning is late
- Defines the errors and how to test the time

**Sample answer:**

- Tables: `product` keeps the physical quantity. `reservation` has `id`, `sku`, `customer_id`, `quantity`, `status` (`active`, `paid` or `cancelled`) and `expires_at`, in UTC. The available units are the physical quantity minus the sum of the reservations that are `active` and have `expires_at` later than now.
- Operations: `POST /reservations` answers 201 with `Location` and `expires_at`; `GET /reservations/{id}` shows the status; `POST /reservations/{id}/payment` confirms; `DELETE /reservations/{id}` cancels and answers 204. The customer comes from the token, never from the body.
- The last unit: in one transaction I lock the row of the product with `SELECT ... FOR UPDATE`, calculate the available units and insert the reservation. The second customer waits for the lock, sees zero and receives 409. A check in Python without the lock would let both pass. The cost is a short queue for a product that many people want.
- When the time ends, nothing needs to run: the calculation already ignores the reservation. A periodic task only cleans old rows, so a delay in it does not hold any unit.
- The payment can finish in the last second. I would authorize the amount first, without charging. Then, in one transaction with the same lock, I check that the reservation is still valid, mark it as `paid` and reduce the physical quantity. After that I capture the amount, or cancel the authorization if the reservation expired.
- Errors: 404 for a product that does not exist or a reservation of another customer, 409 for units not available or a reservation that expired, and 422 for an invalid quantity. An `Idempotency-Key` in the creation avoids two reservations when the client repeats the request.
- Tests: the time comes from a dependency, `get_now`, and the test replaces it to move to 14:59 and to 15:00, without waiting. The dispute for the last unit needs a test with two simultaneous transactions in the real database, because SQLite does not have `FOR UPDATE`.

### 5. Your questions

- Asks questions that show interest in how the team works

**Sample answer:**

- When a change causes a problem in production, how do you go back, and how long does it take?
- Which part of the system does the team want to improve this year, and what stopped you until now?
- These questions ask about real cases. The answers show if the team can publish without fear and if it has time for quality.

## Evaluation

Add the points and write one thing that went well and one to practice. With less than half of the points, study the lessons of the weakest part. Between half and 80%, repeat the interview in some days, with another person. Above 80%, try the next level or a new topic. The maximum here is 42 points. People give the points: no program and no AI evaluates the interview, and the total does not predict the result of a real one.

## Navigation

[Guide](../../../README.md) · [Previous: Junior Mock Interview](../junior/README.md) · [Next: Senior Mock Interview](../senior/README.md)
