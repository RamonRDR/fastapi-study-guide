# Mid-level Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check Mid-level FastAPI knowledge with 12 deterministic questions

## How to answer

Each question has one right answer. In every code block, `app` is a FastAPI application and the imports were left out. Write one letter for each question, from 1 to 12, and check them in the root of the repository. The program only compares letters: it uses the standard library and saves nothing. The explanations are at the end of the page.

Type your 12 letters in the place of the example:

```bash
python -m scripts.quiz mid ABCDABCDABCD
```

## Question 1

The route raises an exception. What happens to the connection?

```python
events = []


def get_connection():
    events.append("open")
    try:
        yield "connection"
    finally:
        events.append("close")
```

- **A.** It stays open until the server stops
- **B.** It is closed, because `finally` always runs
- **C.** It is closed only when the route succeeds
- **D.** FastAPI opens another one

## Question 2

Two dependencies of the same request use `Depends(get_user)`. How many times does `get_user` run by default?

- **A.** Once in the request
- **B.** Twice in the request
- **C.** Once for the whole application
- **D.** Once for each worker

## Question 3

A list has 10 products, and the code reads `product.tags` of each one with the default loading. How many queries run?

- **A.** 1
- **B.** 2
- **C.** 10
- **D.** 11

## Question 4

`session.commit()` raises IntegrityError because the SKU exists. What must come before using the same session again?

- **A.** `session.commit()`
- **B.** `session.refresh(product)`
- **C.** `session.rollback()`
- **D.** `session.flush()`

## Question 5

A table with rows needs a new required column. Which order is safe?

- **A.** Add it optional, fill the rows, make it required
- **B.** Add it required, then fill the rows
- **C.** Delete the rows, then add it required
- **D.** Create the table again with `create_all`

## Question 6

Who can read the claims of a signed JWT?

- **A.** Only the server that has the key
- **B.** Only the user that logged in
- **C.** Nobody, because they are encrypted
- **D.** Anyone who has the token

## Question 7

The token is valid, but the user does not have the permission of the route. Which status is right?

- **A.** 401
- **B.** 403
- **C.** 404
- **D.** 422

## Question 8

The API allows only the origin `https://shop.example`. A program that is not a browser calls it. What happens?

- **A.** The API answers 401
- **B.** The API answers 403
- **C.** The program receives the normal answer
- **D.** The connection is refused

## Question 9

In `app.dependency_overrides[key] = fake`, what is `key`?

- **A.** The name of the function, as text
- **B.** The original function
- **C.** The address of the route
- **D.** The type of the parameter

## Question 10

The lifespan creates the tables. In which case does it run in a test?

- **A.** When `TestClient(app)` is created
- **B.** In the first request of the client
- **C.** Before each request
- **D.** Inside `with TestClient(app) as client:`

## Question 11

Which route stops the other requests of the same process while it waits?

- **A.** `async def` with `time.sleep(1)`
- **B.** `async def` with `await asyncio.sleep(1)`
- **C.** `def` with `time.sleep(1)`
- **D.** None of them

## Question 12

A paginated list uses LIMIT and OFFSET without ORDER BY. What is the risk?

- **A.** The database refuses the query
- **B.** The total of items is wrong
- **C.** An item can repeat or be missing between pages
- **D.** The pages come in the order of creation, always

## Answers

**1. B** · The exception of the route enters the dependency at `yield`. Without `finally`, the last line would not run.

Difficulty: Intermediate · Lesson: [Class Dependencies and Dependencies with yield](../../modules/m03/class-and-yield-dependencies/README.md)

**2. A** · The result is kept only during the request. `use_cache=False` asks for a new call.

Difficulty: Foundational · Lesson: [Sub-dependencies, Caching and Annotated Aliases](../../modules/m03/sub-dependencies/README.md)

**3. D** · One query for the list and one for each product. With `selectinload`, there would be 2.

Difficulty: Intermediate · Lesson: [Relationships and Loading Strategies](../../modules/m05/relationships/README.md)

**4. C** · The failed transaction must be undone. Until then, the session refuses new work with PendingRollbackError.

Difficulty: Intermediate · Lesson: [Transactions, Constraints and Integrity Errors](../../modules/m05/transactions-and-integrity/README.md)

**5. A** · Without a default, the database refuses a required column when there are rows. `create_all` does not change a table that exists.

Difficulty: Advanced · Lesson: [Migrations with Alembic](../../modules/m05/alembic-migrations/README.md)

**6. D** · The signature stops changes, not reading. Never put a password or private data in the token.

Difficulty: Intermediate · Lesson: [Issuing and Validating Tokens](../../modules/m06/tokens/README.md)

**7. B** · 401 asks for a valid identity. With 403, the identity is known, and logging in again with the same permissions does not help.

Difficulty: Foundational · Lesson: [Scopes and Role-Based Authorization](../../modules/m06/scopes-and-roles/README.md)

**8. C** · CORS is applied by the browser. It does not protect the API from other clients: for that, use authentication.

Difficulty: Foundational · Lesson: [CORS Configuration](../../modules/m06/cors/README.md)

**9. B** · It is the same object given to `Depends`. A name as text is ignored without an error, and the real dependency runs.

Difficulty: Intermediate · Lesson: [Dependency Overrides](../../modules/m07/dependency-overrides/README.md)

**10. D** · Only the `with` block starts and stops the application. Without it, the requests work, but the lifespan does not run.

Difficulty: Intermediate · Lesson: [Testing with TestClient](../../modules/m07/test-client/README.md)

**11. A** · An `async def` route runs in the event loop, so a blocking call stops it. A `def` route runs in a thread of the pool.

Difficulty: Advanced · Lesson: [Sync or Async Path Operations](../../modules/m08/sync-vs-async/README.md)

**12. C** · Without ORDER BY, the database does not promise an order. Sort by something unique, such as the name and then the ID.

Difficulty: Intermediate · Lesson: [Pagination, Filtering and Sorting](../../modules/m04/pagination/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Junior Quiz](../junior/README.md) · [Next: Senior Quiz](../senior/README.md)
