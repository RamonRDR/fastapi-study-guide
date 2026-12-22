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

### 1. Presentación

- Explica el efecto en los usuarios y la causa, sin culpar a una persona
- Da un cambio duradero en el sistema o en el proceso

### 3. Revisión de código

- La llamada bloqueante `charge` dentro de `async def` detiene todas las solicitudes del proceso
- La cantidad nueva se calcula a partir de una lectura antigua, así que una venta hecha durante el pago se pierde
- Sin una clave de idempotencia, una solicitud repetida cobra otra vez
- La factura está solo en la memoria del proceso y se puede perder; un SKU desconocido da 500
- En la primera hora, detiene el daño y avisa a las personas afectadas antes de reescribir el código

### 4. Diseño

- Pregunta sobre volumen, consistencia y quién puede cambiar qué
- Registra movimientos y explica cómo la cantidad se mantiene correcta
- Da a cada socio su propia identidad, permisos y límites
- Planea el contrato, sus versiones y cómo los clientes se enteran de los cambios
- Dice cómo observar, recuperar y publicar, y qué queda fuera de la primera versión

### 5. Tus preguntas

- Hace preguntas que muestran interés en cómo trabaja el equipo

## Evaluación

Suma los puntos y escribe una cosa que salió bien y una para practicar. Con menos de la mitad de los puntos, estudia las lecciones de la parte más débil. Entre la mitad y el 80%, repite la entrevista en unos días, con otra persona. Por encima del 80%, prueba el siguiente nivel o un tema nuevo. El máximo aquí es de 50 puntos. Los puntos los dan personas: ningún programa y ninguna IA evalúa la entrevista, y el total no predice el resultado de una real.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Simulacro de entrevista Mid-level](../mid/README.es.md)
