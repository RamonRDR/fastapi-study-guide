# Simulacro de entrevista Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Completar un simulacro de entrevista Senior de 60 minutos y autoevaluarse con su rúbrica

## Cómo hacer la entrevista

Una persona entrevista y la otra es candidata. Quien entrevista abre esta página y comparte solo la tarea y el código de cada parte, nunca la sección para quien entrevista. Usa un reloj y detén cada parte en su tiempo, aunque no esté completa. Si practicas sin otra persona, grábate y lee la última sección solo al final.

## Cronograma

| Parte | Minutos | Puntos |
| --- | --- | --- |
| Presentación | 4 | 4 |
| Preguntas técnicas | 16 | 24 |
| Revisión de código | 15 | 10 |
| Diseño | 20 | 10 |
| Tus preguntas | 5 | 2 |
| Total | 60 | 50 |

## 1. Presentación

Preséntate y describe un incidente o una migración difícil en la que tuviste una responsabilidad. Di qué cambiaste después para que no volviera a ocurrir.

## 2. Preguntas técnicas

Haz una pregunta a la vez. Usa la pregunta de seguimiento cuando sobre tiempo. Las respuestas de ejemplo y los criterios están en la página de preguntas técnicas.

- 17. Dos clientes compran la última unidad al mismo tiempo. ¿Cómo garantizas que solo uno lo consiga?
- 19. Un campo de una API pública debe cambiar de tipo. ¿Cómo decides si creas una versión 2, y cómo retiras la versión 1?
- 22. El servicio pasa de uno a varios workers y máquinas. ¿Qué puede dejar de funcionar?
- 21. Después de un pedido, el sistema debe enviar una factura. ¿Cuándo basta BackgroundTasks, y cuándo necesitas una cola?

[Preguntas de entrevista técnica](../../questions/README.es.md)

## 3. Revisión de código

Después de una promoción, algunos clientes pagaron dos veces, el stock es incorrecto y todas las operaciones se volvieron lentas. `charge` llama al servicio de pago y puede tardar 10 segundos. `session` viene de una dependencia para cada solicitud. Los imports se omitieron. Encuentra las causas, di qué haces en la primera hora y propón la corrección.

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

## 4. Diseño

La tienda tendrá cinco almacenes, una aplicación móvil y 20 socios que leen y cambian el stock por API. Diseña el servicio. Empieza por las preguntas que harías antes de dibujar cualquier cosa.

## 5. Tus preguntas

Prepara dos preguntas sobre el equipo, las pruebas, la publicación de cambios o los primeros meses de trabajo.

## Para quien entrevista: criterios

Da a cada criterio 0 puntos cuando no apareció, 1 cuando apareció con ayuda o sin un motivo, y 2 cuando la persona candidata lo explicó sin ayuda. En las preguntas técnicas, usa los tres criterios de cada una, en la página indicada.

Cada respuesta de ejemplo es una buena respuesta, no la única. Da los puntos por los criterios, y acepta otra solución con un buen motivo. Las historias y los números son ejemplos: la persona candidata cuenta los suyos.

### 1. Presentación

- Explica el efecto en los usuarios y la causa, sin culpar a una persona
- Da un cambio duradero en el sistema o en el proceso

**Respuesta de ejemplo:**

- Soy responsable del back-end de una tienda. Teníamos que cambiar la columna de precio de un número decimal a un entero en centavos, en una tabla con 30 millones de filas.
- El efecto: la migración bloqueó la tabla, y los clientes no pudieron comprar durante 12 minutos. Decidí cancelarla, la base de datos volvió al estado anterior, y avisamos al equipo de soporte.
- La causa estaba en nuestro proceso: probamos solo con una tabla pequeña, y la revisión no preguntó cuánto duraría el bloqueo. Cualquiera de nosotros podría haberla aprobado, y fui yo quien la aprobó.
- La rehicimos por pasos: crear la columna nueva, escribir en las dos, copiar las filas antiguas en grupos pequeños, cambiar la lectura y solo después eliminar la columna antigua. Desde entonces, cada migración se ejecuta en CI con un límite de tiempo para bloqueos, y en una copia con el tamaño real antes de la publicación.

### 3. Revisión de código

- La llamada bloqueante `charge` dentro de `async def` detiene todas las solicitudes del proceso
- La cantidad nueva se calcula a partir de una lectura antigua, así que una venta hecha durante el pago se pierde
- Sin una clave de idempotencia, una solicitud repetida cobra otra vez
- La factura está solo en la memoria del proceso y se puede perder; un SKU desconocido da 500
- En la primera hora, detiene el daño y avisa a las personas afectadas antes de reescribir el código

**Respuesta de ejemplo:**

- En la primera hora no reescribo el código. Apago la creación de pedidos, o la limito, y mantengo la lectura. Guardo los logs, comparo los pagos con los pedidos para listar quién pagó dos veces, y aviso a soporte y a esos clientes de que el dinero se devolverá. Después reviso el stock de los productos de la oferta.
- Todo lento: `charge` bloquea hasta 10 segundos dentro de `async def`, así que el event loop se detiene y ninguna otra solicitud del proceso avanza.
- Stock incorrecto: el código lee la cantidad, espera el pago y escribe un número calculado antes. Con varios procesos, dos pedidos leen 10 y los dos escriben 9, así que se pierde una venta.
- Pago doble: la operación era lenta, los clientes repitieron la solicitud, y no hay clave de idempotencia. El código también cobra antes de guardar, así que un fallo en la base de datos deja un pago sin pedido.
- Dos defectos menores: `BackgroundTasks` guarda la factura solo en memoria, y un reinicio la pierde; y un SKU desconocido devuelve `None`, así que la comparación falla con 500 en lugar de 404.
- Corrección, la solicitud: usar `def` y exigir una `Idempotency-Key`, única por cliente. Una transacción corta guarda el pedido como `pending`, un job para el pago, y el stock con `UPDATE product SET quantity = quantity - :n WHERE sku = :sku AND quantity >= :n`. Si no cambia ninguna fila, responder 404 o 409. Una clave repetida devuelve el mismo pedido.
- Corrección, el pago: un worker separado llama a `charge` con un límite de tiempo y envía la misma clave al servicio de pago. Con éxito, marca el pedido como `paid` y crea el job de la factura. Con un rechazo, cancela el pedido y devuelve las unidades. Cuando el resultado es desconocido, consulta al servicio de pago antes de intentarlo otra vez.
- Antes de activarla otra vez, pruebo dos pedidos simultáneos para la última unidad y la misma clave enviada dos veces. Después la abro a una pequeña parte de los clientes y vigilo los pagos por pedido.

### 4. Diseño

- Pregunta sobre volumen, consistencia y quién puede cambiar qué
- Registra movimientos y explica cómo la cantidad se mantiene correcta
- Da a cada socio su propia identidad, permisos y límites
- Planea el contrato, sus versiones y cómo los clientes se enteran de los cambios
- Dice cómo observar, recuperar y publicar, y qué queda fuera de la primera versión

**Respuesta de ejemplo:**

- Primero las preguntas: ¿cuántas solicitudes y cambios por segundo, y a qué hora? ¿Un almacén puede trabajar sin red? ¿La aplicación puede mostrar una cantidad de hace algunos segundos? ¿Qué socios solo leen, y qué stock puede cambiar cada uno? ¿Quién decide cuando dos números son diferentes?
- Supongo 200 lecturas y 20 cambios por segundo, una lectura que puede tener cinco segundos de retraso, y una venta que nunca puede usar una unidad que no existe. Para esto, un servicio FastAPI y una base de datos PostgreSQL bastan; yo no empezaría con microservicios.
- Datos: `movement` registra cada cambio, con almacén, SKU, diferencia, motivo, autor y una clave de idempotencia, y nunca se edita. `stock` tiene una fila por almacén y SKU. Los dos cambian en la misma transacción, y `stock` solo cambia si el resultado no es negativo. Una tarea diaria compara la suma de los movimientos con `stock`. Una transferencia son dos movimientos con el mismo número.
- Acceso: cada socio tiene sus propias credenciales, tokens cortos, scopes como `stock:read` y `stock:write`, y una lista de almacenes. La consulta filtra por esa lista, así que un socio no alcanza el stock de otro. El límite de solicitudes es por socio, con 429 y `Retry-After`. En la aplicación, una persona inicia sesión; la aplicación no lleva un secreto.
- Contrato: `/v1` con OpenAPI, y CI compara el documento nuevo con el publicado. Un campo opcional nuevo queda en `/v1`; un cambio que rompe clientes crea `/v2`, con seis meses para que los socios migren y una medida de quién usa todavía la antigua. Los cambios de stock salen como webhooks firmados, enviados desde una tabla outbox, y `GET /v1/movements?after=...` recupera lo que un socio perdió.
- Operación: un ID de solicitud en cada log, y métricas de tasa, errores y tiempo por socio, además de la antigüedad del webhook más viejo sin enviar. Backup continuo, con una restauración probada cada mes. Migraciones en pasos compatibles, y publicación primero en una instancia y un socio, con una vuelta atrás fácil.
- Fuera de la primera versión: trabajo sin red en los almacenes, predicción de demanda, varias regiones y GraphQL. La primera versión tiene un almacén y dos socios. El riesgo que más me preocupa es un conteo inicial incorrecto, así que contaría los productos antes del inicio.

### 5. Tus preguntas

- Hace preguntas que muestran interés en cómo trabaja el equipo

**Respuesta de ejemplo:**

- Cuéntame sobre el último incidente: ¿quién podía decidir durante él, y qué es diferente hoy a causa de él?
- ¿Qué esperan de este puesto en seis meses: decisiones de arquitectura, apoyo a otras personas, o ambas cosas? ¿Cómo sabríamos que va bien?
- Estas preguntas muestran si el equipo aprende de sus problemas y si la responsabilidad viene con el poder de decidir.

## Evaluación

Suma los puntos y escribe una cosa que salió bien y una para practicar. Con menos de la mitad de los puntos, estudia las lecciones de la parte más débil. Entre la mitad y el 80%, repite la entrevista en unos días, con otra persona. Por encima del 80%, prueba el siguiente nivel o un tema nuevo. El máximo aquí es de 50 puntos. Los puntos los dan personas: ningún programa y ninguna IA evalúa la entrevista, y el total no predice el resultado de una real.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Simulacro de entrevista Mid-level](../mid/README.es.md)
