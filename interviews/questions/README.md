# Technical Interview Questions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Prepare answers to 24 technical interview questions with rubrics

## How to practice

Choose a level and answer aloud, without reading the sample answer. Two or three minutes for each question are enough. Record yourself or ask another person to listen. Only after that, read the answer below, evaluate what you said, and answer the follow-up question. The sample answer is one good answer, not a text to memorize: use your own words and your own examples.

## Rubric

Each question has three criteria. Give points to each one:

- **0**: you did not mention it, or it was wrong.
- **1**: you mentioned it, without a reason or an example.
- **2**: you explained it with a reason or an example.

The maximum is 6 points for a question and 48 for a level. With 0 to 2 points, study the lesson again. With 3 or 4, practice the missing criterion. With 5 or 6, go to the follow-up question or to the next level. A person gives the points: no program and no AI evaluates the answers, and the total does not predict the result of a real interview.

## Questions

### Junior

1. What does FastAPI do, and what is the part of Starlette, Pydantic and Uvicorn?
2. How does FastAPI decide whether a parameter comes from the path, the query string or the body?
3. When does an API answer 404, 409 and 422? Give an example of each one.
4. Why would you use different models for the input and the output of the same resource?
5. What is the difference between PUT and PATCH, and how do you write a PATCH with Pydantic?
6. What is a dependency in FastAPI, and why not simply call the function inside the route?
7. Which status, header and body would you send after creating a product? And after deleting it?
8. Where does the page /docs come from, and what can you do to improve it?

### Mid-level

9. When do you write a route with async def, and when with def?
10. How do you give a database session to each request, and why not share one session?
11. A list becomes slow when the number of items grows. How do you find and correct an N+1 problem?
12. Describe the path of a login with a JWT, from the password to a protected route.
13. How do you test an API that uses a database and authentication?
14. Clients complain that every error of your API has a different format. What do you do?
15. Compare pagination with offset and pagination with a cursor.
16. How do you store passwords, and why is SHA-256 not enough?

### Senior

17. Two customers buy the last unit at the same time. How do you guarantee that only one succeeds?
18. You must divide the column name into first_name and last_name without stopping the service. What is your plan?
19. A field of a public API must change its type. How do you decide whether to create a version 2, and how do you retire version 1?
20. An endpoint has a good average time, but some customers wait five seconds. How do you investigate?
21. After an order, the system must send an invoice. When is BackgroundTasks enough, and when do you need a queue?
22. The service goes from one to several workers and machines. What can stop working?
23. When is it worth separating routes, services and data access? When is it too much?
24. You review an API one week before it goes to production. What do you check first?

## Answers and rubrics

### 1. What does FastAPI do, and what is the part of Starlette, Pydantic and Uvicorn?

Junior · Difficulty: Foundational · Lesson: [What FastAPI Is](../../modules/m00/what-is-fastapi/README.md)

**Sample answer:** Uvicorn is the server: it receives the connections and speaks ASGI with the application. Starlette gives FastAPI the routes, requests, responses and middleware. Pydantic validates and converts the data. FastAPI joins them: from the types of my function, it validates the request, resolves the dependencies and writes the OpenAPI document.

**Criteria:**

- Separates the server from the application and names ASGI between them
- Says that Pydantic validates data and Starlette handles HTTP
- Explains that the types of the function create the validation and the documentation

**Follow-up:** What happens if you start the application without a server like Uvicorn?

### 2. How does FastAPI decide whether a parameter comes from the path, the query string or the body?

Junior · Difficulty: Foundational · Lesson: [Receiving a Request Body](../../modules/m01/request-body-basics/README.md)

**Sample answer:** If the name is in the path of the route, it is a path parameter. If the type is simple, such as int or str, it comes from the query string. If the type is a Pydantic model, it comes from the JSON body. When I need something else, I say it with Annotated and Query, Header, Cookie, Form or Body.

**Criteria:**

- Gives the rule of the name in the path
- Distinguishes simple types from Pydantic models
- Shows how to change the source with Annotated

**Follow-up:** How do you make a query parameter required?

### 3. When does an API answer 404, 409 and 422? Give an example of each one.

Junior · Difficulty: Intermediate · Lesson: [Reading Validation Errors (422)](../../modules/m02/validation-errors/README.md)

**Sample answer:** 404: the address or the product does not exist. 409: the request is valid, but it conflicts with the current state, such as creating a SKU that exists. 422: the data does not follow the rules, such as a negative quantity. FastAPI sends 422 before my function runs; I raise 404 and 409 with HTTPException.

**Criteria:**

- Gives a right example of each status
- Knows that the validation runs before the function
- Says that these are errors that the client can correct, unlike 500

**Follow-up:** Why is 200 with an error message in the body a bad idea?

### 4. Why would you use different models for the input and the output of the same resource?

Junior · Difficulty: Intermediate · Lesson: [Separate Input and Output Models](../../modules/m02/input-output-models/README.md)

**Sample answer:** The client should not choose fields such as the ID, and should not receive fields such as the cost or a password hash. With one model for creation and another for the answer, each one says exactly what is allowed. If the database changes, the public contract does not change by accident.

**Criteria:**

- Protects fields that the client must not write
- Protects fields that the client must not see
- Connects the output model with response_model or the return type

**Follow-up:** What happens to an extra field that your function returns?

### 5. What is the difference between PUT and PATCH, and how do you write a PATCH with Pydantic?

Junior · Difficulty: Foundational · Lesson: [Partial Updates with PATCH](../../modules/m02/partial-updates/README.md)

**Sample answer:** PUT replaces the whole resource, so the client sends all the fields. PATCH changes only what was sent. In the model of PATCH the fields are optional, and I use model_dump with exclude_unset=True, to separate a field that was not sent from one sent with a value.

**Criteria:**

- Explains replacement and partial change
- Uses exclude_unset or an equivalent idea
- Notices the difference between a missing field and null

**Follow-up:** Is PUT idempotent? And PATCH?

### 6. What is a dependency in FastAPI, and why not simply call the function inside the route?

Junior · Difficulty: Intermediate · Lesson: [Dependency Injection with Depends](../../modules/m03/dependency-injection/README.md)

**Sample answer:** It is a function that FastAPI calls before the route, with parameters read from the request. The route only declares what it needs. The rule is written once, its parameters appear in the documentation, a resource can be closed with yield, and the tests can replace it with dependency_overrides.

**Criteria:**

- Says that FastAPI calls the function and reads its parameters
- Gives a real use, such as a session or the current user
- Mentions an advantage over a direct call

**Follow-up:** What happens when two dependencies of the same request need the same third one?

### 7. Which status, header and body would you send after creating a product? And after deleting it?

Junior · Difficulty: Foundational · Lesson: [Choosing Status Codes](../../modules/m01/status-codes/README.md)

**Sample answer:** After the creation: 201, the header Location with the address of the new product, and the product in the body, with the fields created by the server. After the deletion: 204 without a body. If the product does not exist, 404.

**Criteria:**

- Uses 201 and 204 in the right places
- Mentions Location for the creation
- Knows that 204 has no body and that FastAPI uses 200 by default

**Follow-up:** What should happen when the client deletes the same product twice?

### 8. Where does the page /docs come from, and what can you do to improve it?

Junior · Difficulty: Foundational · Lesson: [Interactive Docs: Swagger UI and ReDoc](../../modules/m00/interactive-docs/README.md)

**Sample answer:** FastAPI creates an OpenAPI document from the routes, types and models, and serves it at /openapi.json. Swagger UI only shows this document. I improve it with good names, a summary and a description, examples in the fields, tags, and the errors that each operation can send.

**Criteria:**

- Separates the OpenAPI document from the page that shows it
- Says that the document comes from the code
- Gives at least two concrete improvements

**Follow-up:** Does hiding /docs in production protect the API?

### 9. When do you write a route with async def, and when with def?

Mid-level · Difficulty: Intermediate · Lesson: [Sync or Async Path Operations](../../modules/m08/sync-vs-async/README.md)

**Sample answer:** With async def, the route runs in the event loop, so everything slow inside it must use await with an async library. With def, FastAPI runs it in a pool of threads, so a blocking call, such as a normal database session, does not stop the other requests. The worst case is a blocking call inside async def. For heavy calculation, neither helps: use another process.

**Criteria:**

- Says where each type of route runs
- Identifies the blocking call inside async def as the main error
- Knows the limit of the threads or the case of heavy calculation

**Follow-up:** How would you discover that a route is blocking the event loop?

### 10. How do you give a database session to each request, and why not share one session?

Mid-level · Difficulty: Intermediate · Lesson: [One Session per Request](../../modules/m05/session-per-request/README.md)

**Sample answer:** One engine lives for the whole application and has the pool of connections. A dependency with yield opens a Session for each request and closes it at the end. A session keeps the objects and the transaction of one unit of work and is not safe for several threads: if it is shared, one request sees or undoes the changes of another.

**Criteria:**

- Separates the engine from the session
- Uses a dependency that closes the session also after an error
- Explains the risk of sharing the transaction or the objects

**Follow-up:** Where do you call commit: in the route, in the service or in the dependency?

### 11. A list becomes slow when the number of items grows. How do you find and correct an N+1 problem?

Mid-level · Difficulty: Intermediate · Lesson: [Relationships and Loading Strategies](../../modules/m05/relationships/README.md)

**Sample answer:** I count the queries of one request, with the log of the engine or an event. If there is one query for the list and one more for each item, a relationship is being loaded inside the loop. I load it together with selectinload, or joinedload when it is a single object, and only the columns that the answer uses. Then I write a test that limits the number of queries.

**Criteria:**

- Measures the number of queries before changing the code
- Explains where the additional queries come from
- Corrects it with eager loading and prevents its return

**Follow-up:** When can loading everything together be worse?

### 12. Describe the path of a login with a JWT, from the password to a protected route.

Mid-level · Difficulty: Intermediate · Lesson: [Issuing and Validating Tokens](../../modules/m06/tokens/README.md)

**Sample answer:** The client sends the username and the password in a form, with HTTPS. The server compares the password with the saved hash and signs a token with the user and a short expiration. The client sends it in Authorization: Bearer. A dependency verifies the signature, the algorithm and the expiration, loads the user, and answers 401 if something is wrong. Another one checks the permission and answers 403.

**Criteria:**

- Describes the steps in the right order
- Verifies signature, algorithm and expiration
- Separates authentication, 401, from authorization, 403

**Follow-up:** How do you end the access of a user before the token expires?

### 13. How do you test an API that uses a database and authentication?

Mid-level · Difficulty: Intermediate · Lesson: [A Testing Strategy for APIs](../../modules/m07/testing-strategy/README.md)

**Sample answer:** I use TestClient and look at the status and the body, as a client would. Each test receives its own database, through dependency_overrides on the session. For most tests, I replace the current user; a few use the real login, a wrong token and a user without permission. The business rules have direct tests, without HTTP. I also test the errors, not only the success.

**Criteria:**

- Isolates the data of each test
- Uses overrides, but keeps some tests with the real authentication
- Tests errors and permissions, not only the success

**Follow-up:** What can a test with SQLite hide when production uses PostgreSQL?

### 14. Clients complain that every error of your API has a different format. What do you do?

Mid-level · Difficulty: Intermediate · Lesson: [A Consistent Error Contract](../../modules/m04/error-contract/README.md)

**Sample answer:** I choose one format, such as application/problem+json from RFC 9457, with a stable code for programs and a text for people. Then I register handlers for the exceptions of my code, for HTTPException of Starlette, for the validation and for the unexpected ones. The last one does not show internal details. I document the errors and test each one. If the format changes for existing clients, it needs a new version or a transition.

**Criteria:**

- Defines one format with a stable field for programs
- Covers validation, framework and unexpected errors
- Protects internal details and existing clients

**Follow-up:** What do you record in the log that you do not send to the client?

### 15. Compare pagination with offset and pagination with a cursor.

Mid-level · Difficulty: Advanced · Lesson: [Pagination, Filtering and Sorting](../../modules/m04/pagination/README.md)

**Sample answer:** Offset is simple and lets the client go to any page, but the database reads and discards all the previous rows, and an insertion between two requests repeats or hides items. A cursor keeps the position of the last item, such as the date and the ID, so each page costs the same and does not move. In exchange, there is no jump to page 50. Both need a unique order and a maximum limit.

**Criteria:**

- Gives one advantage and one problem of each
- Requires a unique order
- Requires a maximum size for the page

**Follow-up:** Would you always return the total number of items?

### 16. How do you store passwords, and why is SHA-256 not enough?

Mid-level · Difficulty: Intermediate · Lesson: [Password Hashing](../../modules/m06/password-hashing/README.md)

**Sample answer:** I store only a hash made for passwords, such as Argon2id, with a random salt for each one, through a known library. SHA-256 is fast, so someone with the leaked table can try billions of passwords. Argon2 is slow and uses memory on purpose. The parameters are saved with the hash, so I can make them stronger later, at the next login.

**Criteria:**

- Uses a slow hash made for passwords, with a salt
- Explains the attack after a leak
- Uses a library and never writes the password in a log

**Follow-up:** What is the salt for, if it is saved next to the hash?

### 17. Two customers buy the last unit at the same time. How do you guarantee that only one succeeds?

Senior · Difficulty: Advanced · Lesson: [Transactions, Constraints and Integrity Errors](../../modules/m05/transactions-and-integrity/README.md)

**Sample answer:** Reading the quantity and saving the result later loses an update. I put the condition in the change: UPDATE with quantity >= n in the WHERE, and I check the number of rows. If it is zero, I answer 409. The order and the stock go in the same transaction, and a CHECK constraint stops a negative value. When the rule involves more rows, I use a lock or a version column. For repeated requests, I add an idempotency key.

**Criteria:**

- Shows how the update is lost
- Lets the database decide, in one step or with a lock
- Keeps the order and the stock in one transaction

**Follow-up:** Why does a lock in Python not solve it with four workers?

### 18. You must divide the column name into first_name and last_name without stopping the service. What is your plan?

Senior · Difficulty: Advanced · Lesson: [Evolving Data Safely](../../modules/m05/data-evolution/README.md)

**Sample answer:** First I add the two columns, accepting NULL. Then I publish code that writes the old and the new ones, and copy the old rows in small batches. After I verify the data, I publish code that reads the new ones. Only when no version uses the old column do I remove it. Each step works with the version before it, so I can go back. I also decide who corrects the names that cannot be divided automatically.

**Criteria:**

- Separates the plan into steps compatible with two versions
- Copies and verifies the old data
- Says how to go back and when the old column can go

**Follow-up:** What is the risk of a downgrade that removes the new columns?

### 19. A field of a public API must change its type. How do you decide whether to create a version 2, and how do you retire version 1?

Senior · Difficulty: Advanced · Lesson: [API Versioning Strategies](../../modules/m09/versioning-strategies/README.md)

**Sample answer:** Changing a type breaks clients. First I try a compatible change: a new field next to the old one. If many things change, I create version 2, with the same business rules and only another layer of models. For version 1, I mark it as deprecated, send Deprecation, Sunset and Link, tell the clients, and measure who still uses it. I turn it off after the announced date, when the use is known.

**Criteria:**

- Recognizes the breaking change and tries a compatible one
- Does not duplicate the business rules between versions
- Announces a date and measures the use before turning it off

**Follow-up:** How does a test tell you that a change breaks the contract?

### 20. An endpoint has a good average time, but some customers wait five seconds. How do you investigate?

Senior · Difficulty: Advanced · Lesson: [Measuring Performance](../../modules/m08/measuring-performance/README.md)

**Sample answer:** The average hides the slow cases, so I look at percentiles, such as p95 and p99, and at what the slow requests have in common: customer, size, hour. Then I divide the time of one request: waiting for a connection, queries, external calls, serialization. I check blocking calls in async def and a full pool. I change one thing, measure again with similar data, and define a limit and an alert.

**Criteria:**

- Uses percentiles and groups instead of the average
- Divides the time before proposing a correction
- Measures again after one change

**Follow-up:** When would you add a cache, and what new problem does it bring?

### 21. After an order, the system must send an invoice. When is BackgroundTasks enough, and when do you need a queue?

Senior · Difficulty: Advanced · Lesson: [Background Tasks](../../modules/m08/background-tasks/README.md)

**Sample answer:** BackgroundTasks runs in the same process, after the answer. It is enough for short work that can be lost, such as a metric. An invoice cannot be lost, so I save the pending item in the same transaction as the order, and another process reads it, tries again after an error and records the result. Because an attempt can repeat, the sending must be idempotent. I also watch the oldest pending item.

**Criteria:**

- Explains what is lost when the process stops
- Saves the pending work together with the order
- Plans new attempts and repeated deliveries

**Follow-up:** What do you do with an invoice that fails in every attempt?

### 22. The service goes from one to several workers and machines. What can stop working?

Senior · Difficulty: Advanced · Lesson: [Workers, Concurrency and Limits](../../modules/m08/workers-and-concurrency/README.md)

**Sample answer:** Everything in the memory of the process: caches, counters, rate limits, locks and sessions of users now have a copy in each one, so they go to a database or a shared service. Tasks in the lifespan run once per process, and migrations must run once, before. Local files are not shared. The connections multiply: workers times the size of the pool must fit in the database. The health check and the shutdown must also work for each process.

**Criteria:**

- Finds the state in memory and moves it
- Calculates the total of database connections
- Separates what runs once from what runs in each process

**Follow-up:** How do you replace the version without losing requests?

### 23. When is it worth separating routes, services and data access? When is it too much?

Senior · Difficulty: Intermediate · Lesson: [Separating Routes, Services and Repositories](../../modules/m03/service-layer/README.md)

**Sample answer:** I separate them when there are business rules used in more than one place, such as an API and a scheduled task, or when I want to test them without HTTP. The route translates HTTP, the service decides, and it raises its own exceptions. In a small CRUD without rules, a layer that only passes the call adds files and no value. I start simple and move the rule when it appears.

**Criteria:**

- Gives a concrete reason to separate
- Keeps HTTP out of the business rules
- Recognizes the cost of a layer without a rule

**Follow-up:** How do you introduce this separation in a large project that already exists?

### 24. You review an API one week before it goes to production. What do you check first?

Senior · Difficulty: Advanced · Lesson: [Secrets, Rate Limits and Hardening](../../modules/m06/secrets-and-hardening/README.md)

**Sample answer:** I start with what cannot be undone. Data: is there a tested backup, and are the migrations tested with a copy? Access: which routes work without authentication, and can one user read the data of another? Secrets: are they out of the repository, and different in each environment? Then limits of size and rate, timeouts, errors without internal details, logs without personal data, health, alerts, and how to go back. Each finding gets a priority and an owner.

**Criteria:**

- Orders the checks by risk, instead of a list without priority
- Checks whether a user can reach the data of another
- Includes recovery: backup, alert and return to the previous version

**Follow-up:** What finding would make you delay the launch?

## Navigation

[Guide](../../README.md) · [Previous: Challenges](../../challenges/README.md) · [Next: Junior Mock Interview](../mocks/junior/README.md)
