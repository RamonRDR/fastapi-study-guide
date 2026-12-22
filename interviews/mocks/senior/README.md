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

### 1. Introduction

- Explains the effect on the users and the cause, without blaming a person
- Gives a lasting change in the system or in the process

### 3. Code review

- The blocking call `charge` inside `async def` stops all the requests of the process
- The new quantity is calculated from an old reading, so a sale made during the payment is lost
- Without an idempotency key, a repeated request charges again
- The invoice is only in the memory of the process and can be lost; an unknown SKU gives 500
- In the first hour, stops the damage and tells the people affected before rewriting the code

### 4. Design

- Asks about volume, consistency and who can change what
- Records movements and explains how the quantity stays right
- Gives each partner its own identity, permissions and limits
- Plans the contract, its versions and how clients learn about changes
- Says how to observe, recover and publish, and what stays out of the first version

### 5. Your questions

- Asks questions that show interest in how the team works

## Evaluation

Add the points and write one thing that went well and one to practice. With less than half of the points, study the lessons of the weakest part. Between half and 80%, repeat the interview in some days, with another person. Above 80%, try the next level or a new topic. The maximum here is 50 points. People give the points: no program and no AI evaluates the interview, and the total does not predict the result of a real one.

## Navigation

[Guide](../../../README.md) · [Previous: Mid-level Mock Interview](../mid/README.md)
