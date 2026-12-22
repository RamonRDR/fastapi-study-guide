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

### 1. Introduction

- Compares at least two options
- Gives a result, even when it was not good

### 3. Code review

- The text of the user goes into the SQL: injection. Use a parameter
- The signature of the token is not verified, so anyone can delete a product
- One session is shared by all the requests
- `async def` with a blocking query stops the event loop
- The deletion of a product that does not exist answers 200, instead of 404, and the list has no limit

### 4. Design

- Separates the reservation from the product, with a status and an expiration
- Lets the database decide who receives the last unit
- Does not count an expired reservation, even if the cleaning is late
- Defines the errors and how to test the time

### 5. Your questions

- Asks questions that show interest in how the team works

## Evaluation

Add the points and write one thing that went well and one to practice. With less than half of the points, study the lessons of the weakest part. Between half and 80%, repeat the interview in some days, with another person. Above 80%, try the next level or a new topic. The maximum here is 42 points. People give the points: no program and no AI evaluates the interview, and the total does not predict the result of a real one.

## Navigation

[Guide](../../../README.md) · [Previous: Junior Mock Interview](../junior/README.md) · [Next: Senior Mock Interview](../senior/README.md)
