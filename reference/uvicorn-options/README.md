# Uvicorn Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Uvicorn Options category by purpose, signature, example and the lesson that teaches it

## How to use this page

Each entry has its purpose, the option, an example and the lesson that teaches it. Run the commands in the folder of an application, or with `--app-dir`, and stop the server with Ctrl+C.

## --host and --port

Where the server listens. 127.0.0.1 accepts only your computer; 0.0.0.0 accepts the network.

Signature:

```text
--host TEXT --port INTEGER
```

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Lesson: [ASGI and the Uvicorn Server](../../modules/m00/asgi-and-uvicorn/README.md)

## --app-dir

The folder where the server looks for the module `main`. This guide uses it to run each step from the root.

Signature:

```text
--app-dir TEXT
```

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/solution
```

Lesson: [Your First FastAPI Application](../../modules/m00/first-application/README.md)

## --reload

Restarts when a file changes. Only for development: it does not work together with several workers.

Signature:

```text
--reload
```

```bash
python -m uvicorn main:app --reload
```

Lesson: [Auto-reload, Logs and Debugging](../../modules/m00/reload-and-debugging/README.md)

## --workers

How many processes answer the requests. Each one has its own memory, so shared data must be in a database.

Signature:

```text
--workers INTEGER
```

```bash
python -m uvicorn main:app --workers 2
```

Lesson: [Workers, Concurrency and Limits](../../modules/m08/workers-and-concurrency/README.md)

## --log-level

How much the server writes. `--no-access-log` hides only the line of each request.

Signature:

```text
--log-level LEVEL
```

```bash
python -m uvicorn main:app --log-level warning
```

Only in this reference. Related lesson: [Auto-reload, Logs and Debugging](../../modules/m00/reload-and-debugging/README.md)

## --limit-concurrency

Above this number of connections and tasks, the server answers 503 instead of waiting.

Signature:

```text
--limit-concurrency INTEGER
```

```bash
python -m uvicorn main:app --limit-concurrency 100
```

Lesson: [Workers, Concurrency and Limits](../../modules/m08/workers-and-concurrency/README.md)

## --forwarded-allow-ips

Trusts the address and protocol sent by a proxy, only from these IPs. Do not use `*` on an open network.

Signature:

```text
--proxy-headers --forwarded-allow-ips TEXT
```

```bash
python -m uvicorn main:app --proxy-headers --forwarded-allow-ips 127.0.0.1
```

Only in this reference. Related lesson: [Secrets, Rate Limits and Hardening](../../modules/m06/secrets-and-hardening/README.md)

## --timeout-graceful-shutdown

How many seconds the server waits for the open requests before it stops.

Signature:

```text
--timeout-graceful-shutdown INTEGER
```

```bash
python -m uvicorn main:app --timeout-graceful-shutdown 20
```

Only in this reference. Related lesson: [Lifespan: Startup and Shutdown](../../modules/m03/lifespan/README.md)

## Navigation

[Guide](../../README.md) · [Previous: SQLAlchemy Patterns](../sqlalchemy-patterns/README.md)
