# Senior Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check Senior-level FastAPI knowledge with 12 deterministic questions

## How to answer

Each question has one right answer. In every code block, `app` is a FastAPI application and the imports were left out. Write one letter for each question, from 1 to 12, and check them in the root of the repository. The program only compares letters: it uses the standard library and saves nothing. The explanations are at the end of the page.

Type your 12 letters in the place of the example:

```bash
python -m scripts.quiz senior ABCDABCDABCD
```

## Question 1

A counter lives in a Python variable, and the server runs with 4 workers. What does the client see?

- **A.** One counter shared by the workers
- **B.** An error on the second request
- **C.** Different values, one for each process
- **D.** A counter that is always zero

## Question 2

Two requests take stock of the same product at the same time. Which approach does not lose an update or allow a negative stock?

- **A.** Read the quantity, calculate in Python and save
- **B.** One UPDATE that subtracts, with the condition `quantity >= amount`
- **C.** A variable that says that the product is busy
- **D.** Repeat the request when the quantity is negative

## Question 3

Which change breaks existing clients?

- **A.** A new optional query parameter
- **B.** A new operation
- **C.** A new example in the documentation
- **D.** An optional parameter that becomes required

## Question 4

What does the header `Sunset` tell the client?

- **A.** The date after which the resource may stop working
- **B.** The date when the resource was deprecated
- **C.** The date when the cache expires
- **D.** The address of the new version

## Question 5

The login answers the same 401 for a wrong password and an unknown user, but the second is much faster. What is the best correction?

- **A.** Answer 404 for the unknown user
- **B.** Use a faster hash
- **C.** Verify a dummy hash when the user does not exist
- **D.** Remove the message from the answer

## Question 6

Why does `jwt.decode` receive the list `algorithms`, instead of trusting the header of the token?

- **A.** To make the verification faster
- **B.** Because the attacker controls the header of the token
- **C.** Because the header is encrypted
- **D.** To choose the expiration

## Question 7

A BackgroundTask sends an invoice after the answer. The process stops before it ends. What happens to the invoice?

- **A.** FastAPI sends it when it starts again
- **B.** Another worker continues the task
- **C.** The client receives an error
- **D.** It is lost, and nobody is told

## Question 8

A StreamingResponse has already sent the first part when the generator fails. Which status did the client receive?

- **A.** 200
- **B.** 206
- **C.** 500
- **D.** 503

## Question 9

Which middleware receives the request first?

```python
# Note is a middleware class of the application.
app.add_middleware(Note, name="A")
app.add_middleware(Note, name="B")
app.add_middleware(Note, name="C")
```

- **A.** A
- **B.** B
- **C.** C
- **D.** The order is not defined

## Question 10

A column must change its name, and the service cannot stop. Two versions of the code run together during the deployment. Which plan works?

- **A.** Rename it in a migration just before the deployment
- **B.** Create the new one, write to both, copy, switch the reading, remove the old one
- **C.** Deploy the new code, then rename it
- **D.** Rename it and use the downgrade when something fails

## Question 11

A model loses a field by accident, and the tests of the routes still pass. Which test would notice?

- **A.** One more test of the status
- **B.** A load test
- **C.** A test with a fake database
- **D.** A comparison of the OpenAPI document with a reviewed copy

## Question 12

A production key was pushed to a public repository. What comes first?

- **A.** Revoke the key and create another one
- **B.** Delete the file in a new commit
- **C.** Make the repository private
- **D.** Rewrite the history of the repository

## Answers

**1. C** · Each worker is a process with its own memory. Shared state belongs in a database or in another shared service.

Difficulty: Intermediate · Lesson: [Workers, Concurrency and Limits](../../modules/m08/workers-and-concurrency/README.md)

**2. B** · The database checks and changes in one step. When `rowcount` is 0, there was not enough stock: answer 409.

Difficulty: Advanced · Lesson: [Transactions, Constraints and Integrity Errors](../../modules/m05/transactions-and-integrity/README.md)

**3. D** · Requests that worked without the parameter start to receive 422. The other changes do not affect what clients already send.

Difficulty: Intermediate · Lesson: [Reviewing a Contract Change](../../modules/m09/contract-review/README.md)

**4. A** · `Deprecation` gives the start, `Sunset` the end, and `Link` with `successor-version` the new address.

Difficulty: Intermediate · Lesson: [Deprecation and Sunset](../../modules/m09/deprecation/README.md)

**5. C** · The time tells which users exist. With a dummy hash, the two paths do the same expensive work.

Difficulty: Advanced · Lesson: [Password Hashing](../../modules/m06/password-hashing/README.md)

**6. B** · A forged token could ask for the algorithm `none` or for another one. The server decides what it accepts.

Difficulty: Advanced · Lesson: [Issuing and Validating Tokens](../../modules/m06/tokens/README.md)

**7. D** · The task lives in the memory of the process. Work that cannot be lost needs a durable queue or a table of pending items.

Difficulty: Advanced · Lesson: [Background Tasks](../../modules/m08/background-tasks/README.md)

**8. A** · The status goes before the first part. Validate and open the resources before starting, and let the client notice an incomplete download.

Difficulty: Advanced · Lesson: [Streaming and Large Responses](../../modules/m08/streaming-responses/README.md)

**9. C** · Each one wraps what was added before, so the last one is on the outside.

Difficulty: Intermediate · Lesson: [Middleware and Request Timing](../../modules/m08/middleware/README.md)

**10. B** · In each step, the previous code still works. A direct rename breaks one of the two versions.

Difficulty: Advanced · Lesson: [Evolving Data Safely](../../modules/m05/data-evolution/README.md)

**11. D** · The document has all the fields, so any difference appears. Someone then decides whether the change is intended.

Difficulty: Advanced · Lesson: [Contract and Regression Tests](../../modules/m07/contract-regression-tests/README.md)

**12. A** · Someone may already have copied it. After the exchange, check how the key was used and why it could be committed.

Difficulty: Foundational · Lesson: [Secrets, Rate Limits and Hardening](../../modules/m06/secrets-and-hardening/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Mid-level Quiz](../mid/README.md) · [Next: Challenges](../../challenges/README.md)
