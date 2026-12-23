# Simulacro de entrevista Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Completar un simulacro de entrevista Mid-level de 45 minutos y autoevaluarse con su rúbrica

## Cómo hacer la entrevista

Una persona entrevista y la otra es candidata. Quien entrevista abre esta página y comparte solo la tarea y el código de cada parte, nunca la sección para quien entrevista. Usa un reloj y detén cada parte en su tiempo, aunque no esté completa. Si practicas sin otra persona, grábate y lee la última sección solo al final.

## Cronograma

| Parte | Minutos | Puntos |
| --- | --- | --- |
| Presentación | 3 | 4 |
| Preguntas técnicas | 12 | 18 |
| Revisión de código | 12 | 10 |
| Diseño | 14 | 8 |
| Tus preguntas | 4 | 2 |
| Total | 45 | 42 |

## 1. Presentación

Preséntate y describe una decisión técnica que tomaste en una API. Di qué opciones tenías y cuál fue el resultado.

## 2. Preguntas técnicas

Haz una pregunta a la vez. Usa la pregunta de seguimiento cuando sobre tiempo. Las respuestas de ejemplo y los criterios están en la página de preguntas técnicas.

- 9. ¿Cuándo escribes una ruta con async def, y cuándo con def?
- 12. Describe el camino de un login con JWT, desde la contraseña hasta una ruta protegida.
- 13. ¿Cómo pruebas una API que usa una base de datos y autenticación?

[Preguntas de entrevista técnica](../../questions/README.es.md)

## 3. Revisión de código

Este código está en un pull request. Di qué debe cambiar antes del merge y qué puede esperar. `engine` es un engine de SQLAlchemy, y los imports se omitieron.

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

## 4. Diseño

Un cliente reserva unidades durante 15 minutos antes del pago. Diseña las operaciones y las tablas. Di qué ocurre cuando termina el tiempo y cuando dos clientes quieren la última unidad.

## 5. Tus preguntas

Prepara dos preguntas sobre el equipo, las pruebas, la publicación de cambios o los primeros meses de trabajo.

## Para quien entrevista: criterios

Da a cada criterio 0 puntos cuando no apareció, 1 cuando apareció con ayuda o sin un motivo, y 2 cuando la persona candidata lo explicó sin ayuda. En las preguntas técnicas, usa los tres criterios de cada una, en la página indicada.

Cada respuesta de ejemplo es una buena respuesta, no la única. Da los puntos por los criterios, y acepta otra solución con un buen motivo. Las historias y los números son ejemplos: la persona candidata cuenta los suyos.

### 1. Presentación

- Compara al menos dos opciones
- Da un resultado, incluso cuando no fue bueno

**Respuesta de ejemplo:**

- Trabajo con back-end, y mi último proyecto fue una API de pedidos en FastAPI. El informe del mes tardaba 40 segundos, y el gateway interrumpía la solicitud a los 30.
- Teníamos dos opciones. Una era aumentar el límite de tiempo: era rápida de hacer, pero mantenía una conexión ocupada y el informe iba a crecer. La otra era responder 202 y generar el informe en un worker separado: daba más trabajo, con una cola y una operación más para leer el estado.
- Propuse la segunda, y los errores de tiempo desaparecieron. Pero la publicamos sin una alerta para la cola, y un día el worker estuvo parado dos horas hasta que un cliente nos avisó. Hoy crearía la alerta junto con el worker.

### 3. Revisión de código

- El texto del usuario entra en el SQL: inyección. Usa un parámetro
- La firma del token no se verifica, así que cualquier persona puede borrar un producto
- Una sesión es compartida por todas las solicitudes
- `async def` con una consulta bloqueante detiene el event loop
- Borrar un producto que no existe responde 200, en lugar de 404, y la lista no tiene límite

**Respuesta de ejemplo:**

- Dos problemas impiden el merge porque cualquier persona puede explotarlos. En la lista, `q` entra en el texto del SQL, así que una comilla cambia la consulta. Yo escribiría `WHERE name LIKE :pattern` y enviaría `{"pattern": f"%{q}%"}` como parámetro.
- En la eliminación, `verify_signature: False` acepta un token escrito por cualquier persona. Yo llamaría a `jwt.decode(token, key, algorithms=["HS256"])`, exigiría la expiración, respondería 401 a un token inválido, y después comprobaría el permiso para eliminar, con 403.
- La `session` compartida también impide el merge. Una sesión no es segura para solicitudes simultáneas: una puede confirmar o cancelar el trabajo de otra. Yo crearía una sesión por solicitud en una dependencia con `yield`.
- `async def` con una consulta síncrona detiene el event loop, y todas las solicitudes esperan. La corrección es pequeña, así que la pediría ahora: usar `def`, y FastAPI ejecuta la función en un hilo.
- Dos cosas pueden esperar al próximo pull request, con una issue registrada: 404 cuando `rowcount` es 0 en la eliminación, y paginación con un máximo en la lista. Si la tabla ya es grande, el límite no puede esperar.
- Junto con las correcciones pediría pruebas: una búsqueda con una comilla, un token firmado con otra clave y un usuario sin permiso.

### 4. Diseño

- Separa la reserva del producto, con un estado y una expiración
- Deja que la base de datos decida quién recibe la última unidad
- No cuenta una reserva expirada, aunque la limpieza se retrase
- Define los errores y cómo probar el tiempo

**Respuesta de ejemplo:**

- Tablas: `product` guarda la cantidad física. `reservation` tiene `id`, `sku`, `customer_id`, `quantity`, `status` (`active`, `paid` o `cancelled`) y `expires_at`, en UTC. Las unidades disponibles son la cantidad física menos la suma de las reservas que están `active` y tienen `expires_at` posterior a ahora.
- Operaciones: `POST /reservations` responde 201 con `Location` y `expires_at`; `GET /reservations/{id}` muestra el estado; `POST /reservations/{id}/payment` confirma; `DELETE /reservations/{id}` cancela y responde 204. El cliente viene del token, nunca del cuerpo.
- La última unidad: en una transacción, bloqueo la fila del producto con `SELECT ... FOR UPDATE`, calculo las unidades disponibles e inserto la reserva. El segundo cliente espera el bloqueo, ve cero y recibe 409. Una comprobación en Python sin el bloqueo dejaría pasar a los dos. El costo es una cola corta en un producto muy solicitado.
- Cuando el tiempo termina, nada necesita ejecutarse: el cálculo ya ignora la reserva. Una tarea periódica solo limpia filas antiguas, así que un retraso en ella no retiene ninguna unidad.
- El pago puede terminar en el último segundo. Yo primero autorizaría el importe, sin cobrar. Después, en una transacción con el mismo bloqueo, compruebo que la reserva sigue siendo válida, la marco como `paid` y reduzco la cantidad física. Luego capturo el importe, o cancelo la autorización si la reserva expiró.
- Errores: 404 para un producto que no existe o una reserva de otro cliente, 409 para unidades no disponibles o una reserva expirada, y 422 para una cantidad inválida. Una `Idempotency-Key` en la creación evita dos reservas cuando el cliente repite la solicitud.
- Pruebas: la hora viene de una dependencia, `get_now`, y la prueba la sustituye para ir a 14:59 y a 15:00, sin esperar. La disputa por la última unidad necesita una prueba con dos transacciones simultáneas en la base de datos real, porque SQLite no tiene `FOR UPDATE`.

### 5. Tus preguntas

- Hace preguntas que muestran interés en cómo trabaja el equipo

**Respuesta de ejemplo:**

- Cuando un cambio causa un problema en producción, ¿cómo vuelven atrás, y cuánto tiempo lleva?
- ¿Qué parte del sistema quiere mejorar el equipo este año, y qué lo impidió hasta ahora?
- Estas preguntas piden casos reales. Las respuestas muestran si el equipo puede publicar sin miedo y si tiene tiempo para la calidad.

## Evaluación

Suma los puntos y escribe una cosa que salió bien y una para practicar. Con menos de la mitad de los puntos, estudia las lecciones de la parte más débil. Entre la mitad y el 80%, repite la entrevista en unos días, con otra persona. Por encima del 80%, prueba el siguiente nivel o un tema nuevo. El máximo aquí es de 42 puntos. Los puntos los dan personas: ningún programa y ninguna IA evalúa la entrevista, y el total no predice el resultado de una real.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Simulacro de entrevista Junior](../junior/README.es.md) · [Siguiente: Simulacro de entrevista Senior](../senior/README.es.md)
