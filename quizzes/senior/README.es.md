# Quiz Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comprobar conocimientos de FastAPI de nivel Senior con 12 preguntas deterministas

## Cómo responder

Cada pregunta tiene una respuesta correcta. En cada bloque de código, `app` es una aplicación FastAPI, y los imports se omitieron. Escribe una letra para cada pregunta, de la 1 a la 12, y compruébalas en la raíz del repositorio. El programa solo compara letras: usa la biblioteca estándar y no guarda nada. Las explicaciones están al final de la página.

Escribe tus 12 letras en el lugar del ejemplo:

```bash
python -m scripts.quiz senior ABCDABCDABCD
```

## Pregunta 1

Un contador vive en una variable de Python, y el servidor se ejecuta con 4 workers. ¿Qué ve el cliente?

- **A.** Un contador compartido por los workers
- **B.** Un error en la segunda solicitud
- **C.** Valores diferentes, uno para cada proceso
- **D.** Un contador que siempre es cero

## Pregunta 2

Dos solicitudes toman stock del mismo producto al mismo tiempo. ¿Qué enfoque no pierde una actualización ni permite un stock negativo?

- **A.** Leer la cantidad, calcular en Python y guardar
- **B.** Un UPDATE que resta, con la condición `quantity >= amount`
- **C.** Una variable que dice que el producto está ocupado
- **D.** Repetir la solicitud cuando la cantidad sea negativa

## Pregunta 3

¿Qué cambio rompe a los clientes existentes?

- **A.** Un query parameter opcional nuevo
- **B.** Una operación nueva
- **C.** Un ejemplo nuevo en la documentación
- **D.** Un parámetro opcional que pasa a ser obligatorio

## Pregunta 4

¿Qué le dice el header `Sunset` al cliente?

- **A.** La fecha a partir de la cual el recurso puede dejar de funcionar
- **B.** La fecha en que el recurso quedó obsoleto
- **C.** La fecha en que caduca la caché
- **D.** La dirección de la versión nueva

## Pregunta 5

El login responde el mismo 401 para una contraseña incorrecta y un usuario desconocido, pero el segundo es mucho más rápido. ¿Cuál es la mejor corrección?

- **A.** Responder 404 para el usuario desconocido
- **B.** Usar un hash más rápido
- **C.** Verificar un hash falso cuando el usuario no existe
- **D.** Quitar el mensaje de la respuesta

## Pregunta 6

¿Por qué `jwt.decode` recibe la lista `algorithms`, en lugar de confiar en el header del token?

- **A.** Para hacer la verificación más rápida
- **B.** Porque quien ataca controla el header del token
- **C.** Porque el header está cifrado
- **D.** Para elegir la expiración

## Pregunta 7

Una BackgroundTask envía una factura después de la respuesta. El proceso se detiene antes del final. ¿Qué ocurre con la factura?

- **A.** FastAPI la envía cuando vuelve a iniciar
- **B.** Otro worker continúa la tarea
- **C.** El cliente recibe un error
- **D.** Se pierde, y no se avisa a nadie

## Pregunta 8

Una StreamingResponse ya envió la primera parte cuando falla el generador. ¿Qué estado recibió el cliente?

- **A.** 200
- **B.** 206
- **C.** 500
- **D.** 503

## Pregunta 9

¿Qué middleware recibe la solicitud primero?

```python
# Note is a middleware class of the application.
app.add_middleware(Note, name="A")
app.add_middleware(Note, name="B")
app.add_middleware(Note, name="C")
```

- **A.** A
- **B.** B
- **C.** C
- **D.** El orden no está definido

## Pregunta 10

Una columna debe cambiar de nombre, y el servicio no puede parar. Dos versiones del código se ejecutan juntas durante el despliegue. ¿Qué plan funciona?

- **A.** Renombrarla en una migración justo antes del despliegue
- **B.** Crear la nueva, escribir en las dos, copiar, cambiar la lectura, eliminar la antigua
- **C.** Desplegar el código nuevo y después renombrarla
- **D.** Renombrarla y usar el downgrade cuando algo falle

## Pregunta 11

Un modelo pierde un campo por accidente, y las pruebas de las rutas siguen pasando. ¿Qué prueba lo notaría?

- **A.** Una prueba más del estado
- **B.** Una prueba de carga
- **C.** Una prueba con una base de datos falsa
- **D.** Una comparación del documento OpenAPI con una copia revisada

## Pregunta 12

Una clave de producción se subió a un repositorio público. ¿Qué va primero?

- **A.** Revocar la clave y crear otra
- **B.** Borrar el archivo en un commit nuevo
- **C.** Hacer privado el repositorio
- **D.** Reescribir el historial del repositorio

## Respuestas

**1. C** · Cada worker es un proceso con su propia memoria. El estado compartido va en una base de datos o en otro servicio compartido.

Dificultad: Intermedia · Lección: [Workers, concurrencia y límites](../../modules/m08/workers-and-concurrency/README.es.md)

**2. B** · La base de datos comprueba y cambia en un solo paso. Cuando `rowcount` es 0, no había stock suficiente: responde 409.

Dificultad: Avanzada · Lección: [Transacciones, restricciones y errores de integridad](../../modules/m05/transactions-and-integrity/README.es.md)

**3. D** · Las solicitudes que funcionaban sin el parámetro empiezan a recibir 422. Los otros cambios no afectan a lo que los clientes ya envían.

Dificultad: Intermedia · Lección: [Revisar un cambio de contrato](../../modules/m09/contract-review/README.es.md)

**4. A** · `Deprecation` da el comienzo, `Sunset` el fin, y `Link` con `successor-version` la dirección nueva.

Dificultad: Intermedia · Lección: [Deprecación y sunset](../../modules/m09/deprecation/README.es.md)

**5. C** · El tiempo dice qué usuarios existen. Con un hash falso, los dos caminos hacen el mismo trabajo costoso.

Dificultad: Avanzada · Lección: [Hash de contraseñas](../../modules/m06/password-hashing/README.es.md)

**6. B** · Un token falsificado podría pedir el algoritmo `none` u otro. El servidor decide lo que acepta.

Dificultad: Avanzada · Lección: [Emitir y validar tokens](../../modules/m06/tokens/README.es.md)

**7. D** · La tarea vive en la memoria del proceso. Un trabajo que no puede perderse necesita una cola duradera o una tabla de pendientes.

Dificultad: Avanzada · Lección: [Tareas en segundo plano](../../modules/m08/background-tasks/README.es.md)

**8. A** · El estado va antes de la primera parte. Valida y abre los recursos antes de empezar, y permite que el cliente note una descarga incompleta.

Dificultad: Avanzada · Lección: [Streaming y respuestas grandes](../../modules/m08/streaming-responses/README.es.md)

**9. C** · Cada uno envuelve lo que se añadió antes, así que el último queda por fuera.

Dificultad: Intermedia · Lección: [Middleware y tiempo de solicitud](../../modules/m08/middleware/README.es.md)

**10. B** · En cada paso, el código anterior sigue funcionando. Renombrarla directamente rompe una de las dos versiones.

Dificultad: Avanzada · Lección: [Evolucionar datos con seguridad](../../modules/m05/data-evolution/README.es.md)

**11. D** · El documento tiene todos los campos, así que cualquier diferencia aparece. Alguien decide entonces si el cambio es intencional.

Dificultad: Avanzada · Lección: [Pruebas de contrato y de regresión](../../modules/m07/contract-regression-tests/README.es.md)

**12. A** · Alguien puede haberla copiado ya. Después del cambio, comprueba cómo se usó la clave y por qué pudo entrar en un commit.

Dificultad: Fundamental · Lección: [Secretos, límites de tasa y hardening](../../modules/m06/secrets-and-hardening/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Quiz Mid-level](../mid/README.es.md) · [Siguiente: Desafíos](../../challenges/README.es.md)
