# Quiz Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comprobar conocimientos de FastAPI de nivel Mid-level con 12 preguntas deterministas

## Cómo responder

Cada pregunta tiene una respuesta correcta. En cada bloque de código, `app` es una aplicación FastAPI, y los imports se omitieron. Escribe una letra para cada pregunta, de la 1 a la 12, y compruébalas en la raíz del repositorio. El programa solo compara letras: usa la biblioteca estándar y no guarda nada. Las explicaciones están al final de la página.

Escribe tus 12 letras en el lugar del ejemplo:

```bash
python -m scripts.quiz mid ABCDABCDABCD
```

## Pregunta 1

La ruta lanza una excepción. ¿Qué ocurre con la conexión?

```python
events = []


def get_connection():
    events.append("open")
    try:
        yield "connection"
    finally:
        events.append("close")
```

- **A.** Queda abierta hasta que el servidor se detiene
- **B.** Se cierra, porque `finally` siempre se ejecuta
- **C.** Solo se cierra cuando la ruta tiene éxito
- **D.** FastAPI abre otra

## Pregunta 2

Dos dependencias de la misma solicitud usan `Depends(get_user)`. ¿Cuántas veces se ejecuta `get_user` de forma predeterminada?

- **A.** Una vez en la solicitud
- **B.** Dos veces en la solicitud
- **C.** Una vez para toda la aplicación
- **D.** Una vez para cada worker

## Pregunta 3

Una lista tiene 10 productos, y el código lee `product.tags` de cada uno con la carga predeterminada. ¿Cuántas consultas se ejecutan?

- **A.** 1
- **B.** 2
- **C.** 10
- **D.** 11

## Pregunta 4

`session.commit()` lanza IntegrityError porque el SKU ya existe. ¿Qué debe venir antes de usar la misma sesión otra vez?

- **A.** `session.commit()`
- **B.** `session.refresh(product)`
- **C.** `session.rollback()`
- **D.** `session.flush()`

## Pregunta 5

Una tabla con filas necesita una columna nueva obligatoria. ¿Qué orden es seguro?

- **A.** Crearla opcional, rellenar las filas, hacerla obligatoria
- **B.** Crearla obligatoria y después rellenar las filas
- **C.** Borrar las filas y después crearla obligatoria
- **D.** Crear la tabla otra vez con `create_all`

## Pregunta 6

¿Quién puede leer las claims de un JWT firmado?

- **A.** Solo el servidor que tiene la clave
- **B.** Solo el usuario que inició sesión
- **C.** Nadie, porque están cifradas
- **D.** Cualquier persona que tenga el token

## Pregunta 7

El token es válido, pero el usuario no tiene el permiso de la ruta. ¿Qué estado es el correcto?

- **A.** 401
- **B.** 403
- **C.** 404
- **D.** 422

## Pregunta 8

La API permite solo el origen `https://shop.example`. Un programa que no es un navegador la llama. ¿Qué ocurre?

- **A.** La API responde 401
- **B.** La API responde 403
- **C.** El programa recibe la respuesta normal
- **D.** La conexión se rechaza

## Pregunta 9

En `app.dependency_overrides[key] = fake`, ¿qué es `key`?

- **A.** El nombre de la función, como texto
- **B.** La función original
- **C.** La dirección de la ruta
- **D.** El tipo del parámetro

## Pregunta 10

El lifespan crea las tablas. ¿En qué caso se ejecuta en una prueba?

- **A.** Cuando se crea `TestClient(app)`
- **B.** En la primera solicitud del cliente
- **C.** Antes de cada solicitud
- **D.** Dentro de `with TestClient(app) as client:`

## Pregunta 11

¿Qué ruta detiene las otras solicitudes del mismo proceso mientras espera?

- **A.** `async def` con `time.sleep(1)`
- **B.** `async def` con `await asyncio.sleep(1)`
- **C.** `def` con `time.sleep(1)`
- **D.** Ninguna de ellas

## Pregunta 12

Una lista paginada usa LIMIT y OFFSET sin ORDER BY. ¿Cuál es el riesgo?

- **A.** La base de datos rechaza la consulta
- **B.** El total de elementos es incorrecto
- **C.** Un elemento puede repetirse o faltar entre páginas
- **D.** Las páginas vienen siempre en el orden de creación

## Respuestas

**1. B** · La excepción de la ruta entra en la dependencia en `yield`. Sin `finally`, la última línea no se ejecutaría.

Dificultad: Intermedia · Lección: [Dependencias de clase y dependencias con yield](../../modules/m03/class-and-yield-dependencies/README.es.md)

**2. A** · El resultado se guarda solo durante la solicitud. `use_cache=False` pide una llamada nueva.

Dificultad: Fundamental · Lección: [Subdependencias, caché y alias con Annotated](../../modules/m03/sub-dependencies/README.es.md)

**3. D** · Una consulta para la lista y una para cada producto. Con `selectinload`, serían 2.

Dificultad: Intermedia · Lección: [Relaciones y estrategias de carga](../../modules/m05/relationships/README.es.md)

**4. C** · La transacción fallida debe deshacerse. Hasta entonces, la sesión rechaza trabajo nuevo con PendingRollbackError.

Dificultad: Intermedia · Lección: [Transacciones, restricciones y errores de integridad](../../modules/m05/transactions-and-integrity/README.es.md)

**5. A** · Sin un valor predeterminado, la base de datos rechaza una columna obligatoria cuando hay filas. `create_all` no cambia una tabla que existe.

Dificultad: Avanzada · Lección: [Migraciones con Alembic](../../modules/m05/alembic-migrations/README.es.md)

**6. D** · La firma impide cambios, no la lectura. Nunca pongas una contraseña o datos privados en el token.

Dificultad: Intermedia · Lección: [Emitir y validar tokens](../../modules/m06/tokens/README.es.md)

**7. B** · 401 pide una identidad válida. Con 403, la identidad es conocida, y volver a iniciar sesión con los mismos permisos no ayuda.

Dificultad: Fundamental · Lección: [Scopes y autorización por roles](../../modules/m06/scopes-and-roles/README.es.md)

**8. C** · El navegador es quien aplica CORS. No protege la API de otros clientes: para eso, usa autenticación.

Dificultad: Fundamental · Lección: [Configuración de CORS](../../modules/m06/cors/README.es.md)

**9. B** · Es el mismo objeto dado a `Depends`. Un nombre como texto se ignora sin error, y se ejecuta la dependencia real.

Dificultad: Intermedia · Lección: [Sobrescritura de dependencias](../../modules/m07/dependency-overrides/README.es.md)

**10. D** · Solo el bloque `with` inicia y cierra la aplicación. Sin él, las solicitudes funcionan, pero el lifespan no se ejecuta.

Dificultad: Intermedia · Lección: [Probar con TestClient](../../modules/m07/test-client/README.es.md)

**11. A** · Una ruta `async def` se ejecuta en el event loop, así que una llamada bloqueante lo detiene. Una ruta `def` se ejecuta en un hilo del pool.

Dificultad: Avanzada · Lección: [Path operations síncronas o asíncronas](../../modules/m08/sync-vs-async/README.es.md)

**12. C** · Sin ORDER BY, la base de datos no promete un orden. Ordena por algo único, como el nombre y después el ID.

Dificultad: Intermedia · Lección: [Paginación, filtros y ordenación](../../modules/m04/pagination/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Quiz Junior](../junior/README.es.md) · [Siguiente: Quiz Senior](../senior/README.es.md)
