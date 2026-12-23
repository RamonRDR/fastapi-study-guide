# Senior Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Complete a 60-minute Senior mock interview and self-assess with its rubric

## How to do the interview

One person is the interviewer and the other is the candidate. The interviewer opens this page and shares only the task and the code of each part, never the section for the interviewer. Use a clock and stop each part at its time, even if it is not complete. Alone, record yourself and read the last section only at the end.

## Schedule

| Part | Minutes | Points |
| --- | --- | --- |
| Introduction | 4 | 4 |
| Technical questions | 16 | 24 |
| Code review | 15 | 10 |
| Design | 20 | 10 |
| Your questions | 5 | 2 |
| Total | 60 | 50 |

## 1. Introduction

Present yourself and describe an incident or a difficult migration in which you had a responsibility. Say what you changed afterwards so that it would not happen again.

## 2. Technical questions

Ask one question at a time. Use the follow-up question when there is time left. The sample answers and the criteria are in the page of technical questions.

- 17. Two customers buy the last unit at the same time. How do you guarantee that only one succeeds?
- 19. A field of a public API must change its type. How do you decide whether to create a version 2, and how do you retire version 1?
- 22. The service goes from one to several workers and machines. What can stop working?
- 21. After an order, the system must send an invoice. When is BackgroundTasks enough, and when do you need a queue?

[Technical Interview Questions](../../questions/README.md)

## 3. Code review

After a sale, some customers paid twice, the stock is wrong, and all the operations became slow. `charge` calls the payment service and can take 10 seconds. `session` comes from a dependency for each request. The imports were left out. Find the causes, say what you do in the first hour, and propose the correction.

```python
@app.post("/orders", status_code=201)
async def create_order(order: OrderIn, tasks: BackgroundTasks, session: Annotated[Session, Depends(get_session)]):
    find = text("SELECT quantity FROM product WHERE sku = :sku")
    quantity = session.scalar(find, {"sku": order.sku})
    if quantity < order.quantity:
        raise HTTPException(409, "There is not enough stock.")
    payment = charge(order)
    change = text("UPDATE product SET quantity = :quantity WHERE sku = :sku")
    session.execute(change, {"quantity": quantity - order.quantity, "sku": order.sku})
    session.commit()
    tasks.add_task(send_invoice, payment)
    return {"payment": payment}
```

## 4. Design

The store will have five warehouses, a mobile application and 20 partners that read and change the stock by API. Design the service. Start with the questions that you would ask before drawing anything.

## 5. Your questions

Prepare two questions about the team, the tests, the publication of changes or the first months of work.

## For the interviewer: criteria

Give each criterion 0 points when it did not appear, 1 when it appeared after help or without a reason, and 2 when the candidate explained it alone. For the technical questions, use the three criteria of each one, in the linked page.

Each sample answer is one good answer, not the only one. Give the points by the criteria, and accept another solution with a good reason. The stories and the numbers are examples: the candidate tells their own.

### 1. Introduction

- Explains the effect on the users and the cause, without blaming a person
- Gives a lasting change in the system or in the process

**Sample answer:**

- I am responsible for the back-end of a store. We had to change the price column from a decimal number to an integer in cents, in a table with 30 million rows.
- The effect: the migration locked the table, and customers could not buy for 12 minutes. I decided to cancel it, the database went back to the previous state, and we informed the support team.
- The cause was in our process: we tested only with a small table, and the review did not ask how long the lock would last. Any of us could have approved it, and I did.
- We did it again in steps: add the new column, write to both, copy the old rows in small groups, change the reading and only later remove the old column. Since then, every migration runs in CI with a time limit for locks, and on a copy with the real size before the publication.

### 3. Code review

- The blocking call `charge` inside `async def` stops all the requests of the process
- The new quantity is calculated from an old reading, so a sale made during the payment is lost
- Without an idempotency key, a repeated request charges again
- The invoice is only in the memory of the process and can be lost; an unknown SKU gives 500
- In the first hour, stops the damage and tells the people affected before rewriting the code

**Sample answer:**

- In the first hour I do not rewrite the code. I turn off the creation of orders, or limit it, and keep the reading. I save the logs, compare the payments with the orders to list who paid twice, and tell support and those customers that the money will return. Then I count the stock of the products of the sale.
- Everything slow: `charge` blocks for up to 10 seconds inside `async def`, so the event loop stops and no other request of the process advances.
- Wrong stock: the code reads the quantity, waits for the payment and writes a number calculated before it. With several processes, two orders read 10 and both write 9, so one sale is lost.
- Double payment: the operation was slow, the clients repeated the request, and there is no idempotency key. The code also charges before it saves, so a failure in the database leaves a payment without an order.
- Two smaller defects: `BackgroundTasks` keeps the invoice only in memory, and a restart loses it; and an unknown SKU returns `None`, so the comparison fails with 500 instead of 404.
- Correction, the request: use `def` and require an `Idempotency-Key`, unique for each customer. One short transaction saves the order as `pending`, a job for the payment, and the stock with `UPDATE product SET quantity = quantity - :n WHERE sku = :sku AND quantity >= :n`. If no row changes, answer 404 or 409. A repeated key returns the same order.
- Correction, the payment: a separate worker calls `charge` with a time limit and sends the same key to the payment service. With success, it marks the order as `paid` and creates the job of the invoice. With a refusal, it cancels the order and returns the units. When the result is unknown, it asks the payment service before trying again.
- Before turning it on again, I test two simultaneous orders for the last unit and the same key sent twice. Then I open it to a small part of the customers and watch the payments for each order.

### 4. Design

- Asks about volume, consistency and who can change what
- Records movements and explains how the quantity stays right
- Gives each partner its own identity, permissions and limits
- Plans the contract, its versions and how clients learn about changes
- Says how to observe, recover and publish, and what stays out of the first version

**Sample answer:**

- Questions first: how many requests and changes per second, and at which time? Can a warehouse work without the network? Can the application show a quantity that is some seconds old? Which partners only read, and which stock can each one change? Who decides when two numbers are different?
- I assume 200 reads and 20 changes per second, a reading that can be five seconds old, and a sale that can never use a unit that does not exist. For this, one FastAPI service and one PostgreSQL database are enough; I would not start with microservices.
- Data: `movement` records each change, with warehouse, SKU, difference, reason, author and an idempotency key, and is never edited. `stock` has one row for each warehouse and SKU. The two change in the same transaction, and `stock` changes only if the result is not negative. A daily task compares the sum of the movements with `stock`. A transfer is two movements with the same number.
- Access: each partner has its own credentials, short tokens, scopes such as `stock:read` and `stock:write`, and a list of warehouses. The query filters by that list, so a partner cannot reach the stock of another. The limit of requests is for each partner, with 429 and `Retry-After`. In the application, a person signs in; the application does not carry a secret.
- Contract: `/v1` with OpenAPI, and CI compares the new document with the published one. A new optional field stays in `/v1`; a change that breaks clients creates `/v2`, with six months for the partners to move and a measure of who still uses the old one. Changes in stock go out as signed webhooks, sent from an outbox table, and `GET /v1/movements?after=...` recovers what a partner lost.
- Operation: a request ID in every log, and metrics of rate, errors and time for each partner, plus the age of the oldest webhook that was not sent. Continuous backup, with a restoration tested every month. Migrations in compatible steps, and publication first to one instance and one partner, with an easy way back.
- Out of the first version: work without the network in the warehouses, prediction of demand, several regions and GraphQL. The first version has one warehouse and two partners. The risk that worries me most is a wrong initial count, so I would count the products before the start.

### 5. Your questions

- Asks questions that show interest in how the team works

**Sample answer:**

- Tell me about the last incident: who could decide during it, and what is different today because of it?
- What do you expect from this position in six months: decisions of architecture, support to other people, or both? How would we know that it is going well?
- These questions show if the team learns from its problems and if the responsibility comes with the power to decide.

## Evaluation

Add the points and write one thing that went well and one to practice. With less than half of the points, study the lessons of the weakest part. Between half and 80%, repeat the interview in some days, with another person. Above 80%, try the next level or a new topic. The maximum here is 50 points. People give the points: no program and no AI evaluates the interview, and the total does not predict the result of a real one.

## Navigation

[Guide](../../../README.md) · [Previous: Mid-level Mock Interview](../mid/README.md)
