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

### 1. Presentación

- Compara al menos dos opciones
- Da un resultado, incluso cuando no fue bueno

### 3. Revisión de código

- El texto del usuario entra en el SQL: inyección. Usa un parámetro
- La firma del token no se verifica, así que cualquier persona puede borrar un producto
- Una sesión es compartida por todas las solicitudes
- `async def` con una consulta bloqueante detiene el event loop
- Borrar un producto que no existe responde 200, en lugar de 404, y la lista no tiene límite

### 4. Diseño

- Separa la reserva del producto, con un estado y una expiración
- Deja que la base de datos decida quién recibe la última unidad
- No cuenta una reserva expirada, aunque la limpieza se retrase
- Define los errores y cómo probar el tiempo

### 5. Tus preguntas

- Hace preguntas que muestran interés en cómo trabaja el equipo

## Evaluación

Suma los puntos y escribe una cosa que salió bien y una para practicar. Con menos de la mitad de los puntos, estudia las lecciones de la parte más débil. Entre la mitad y el 80%, repite la entrevista en unos días, con otra persona. Por encima del 80%, prueba el siguiente nivel o un tema nuevo. El máximo aquí es de 42 puntos. Los puntos los dan personas: ningún programa y ninguna IA evalúa la entrevista, y el total no predice el resultado de una real.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Simulacro de entrevista Junior](../junior/README.es.md) · [Siguiente: Simulacro de entrevista Senior](../senior/README.es.md)
