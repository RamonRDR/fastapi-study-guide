# Opciones de uvicorn

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Opciones de uvicorn por finalidad, firma, ejemplo y la lección que enseña el tema

## Cómo usar esta página

Cada entrada tiene la finalidad, la opción, un ejemplo y la lección que enseña el tema. Ejecuta los comandos en la carpeta de una aplicación, o con `--app-dir`, y detén el servidor con Ctrl+C.

## --host and --port

Dónde escucha el servidor. 127.0.0.1 acepta solo tu computadora; 0.0.0.0 acepta la red.

Firma:

```text
--host TEXT --port INTEGER
```

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Lección: [ASGI y el servidor Uvicorn](../../modules/m00/asgi-and-uvicorn/README.es.md)

## --app-dir

La carpeta donde el servidor busca el módulo `main`. Esta guía la usa para ejecutar cada paso desde la raíz.

Firma:

```text
--app-dir TEXT
```

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/solution
```

Lección: [Tu primera aplicación FastAPI](../../modules/m00/first-application/README.es.md)

## --reload

Reinicia cuando cambia un archivo. Solo para desarrollo: no funciona junto con varios workers.

Firma:

```text
--reload
```

```bash
python -m uvicorn main:app --reload
```

Lección: [Recarga automática, logs y depuración](../../modules/m00/reload-and-debugging/README.es.md)

## --workers

Cuántos procesos responden a las solicitudes. Cada uno tiene su memoria, así que los datos compartidos deben estar en una base de datos.

Firma:

```text
--workers INTEGER
```

```bash
python -m uvicorn main:app --workers 2
```

Lección: [Workers, concurrencia y límites](../../modules/m08/workers-and-concurrency/README.es.md)

## --log-level

Cuánto escribe el servidor. `--no-access-log` oculta solo la línea de cada solicitud.

Firma:

```text
--log-level LEVEL
```

```bash
python -m uvicorn main:app --log-level warning
```

Solo en esta referencia. Lección relacionada: [Recarga automática, logs y depuración](../../modules/m00/reload-and-debugging/README.es.md)

## --limit-concurrency

Por encima de este número de conexiones y tareas, el servidor responde 503 en lugar de esperar.

Firma:

```text
--limit-concurrency INTEGER
```

```bash
python -m uvicorn main:app --limit-concurrency 100
```

Lección: [Workers, concurrencia y límites](../../modules/m08/workers-and-concurrency/README.es.md)

## --forwarded-allow-ips

Confía en la dirección y el protocolo enviados por un proxy, solo desde estas IP. No uses `*` en una red abierta.

Firma:

```text
--proxy-headers --forwarded-allow-ips TEXT
```

```bash
python -m uvicorn main:app --proxy-headers --forwarded-allow-ips 127.0.0.1
```

Solo en esta referencia. Lección relacionada: [Secretos, límites de tasa y hardening](../../modules/m06/secrets-and-hardening/README.es.md)

## --timeout-graceful-shutdown

Cuántos segundos espera el servidor por las solicitudes abiertas antes de detenerse.

Firma:

```text
--timeout-graceful-shutdown INTEGER
```

```bash
python -m uvicorn main:app --timeout-graceful-shutdown 20
```

Solo en esta referencia. Lección relacionada: [Lifespan: arranque y cierre](../../modules/m03/lifespan/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Patrones de SQLAlchemy](../sqlalchemy-patterns/README.es.md)
