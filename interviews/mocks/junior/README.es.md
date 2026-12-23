# Simulacro de entrevista Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Completar un simulacro de entrevista Junior de 30 minutos y autoevaluarse con su rúbrica

## Cómo hacer la entrevista

Una persona entrevista y la otra es candidata. Quien entrevista abre esta página y comparte solo la tarea y el código de cada parte, nunca la sección para quien entrevista. Usa un reloj y detén cada parte en su tiempo, aunque no esté completa. Si practicas sin otra persona, grábate y lee la última sección solo al final.

## Cronograma

| Parte | Minutos | Puntos |
| --- | --- | --- |
| Presentación | 3 | 4 |
| Preguntas técnicas | 10 | 18 |
| Revisión de código | 10 | 10 |
| Diseño | 5 | 6 |
| Tus preguntas | 2 | 2 |
| Total | 30 | 40 |

## 1. Presentación

Preséntate y presenta una API que construiste, en tus estudios o en el trabajo. Di qué hace, cuál fue tu parte y qué aprendiste.

## 2. Preguntas técnicas

Haz una pregunta a la vez. Usa la pregunta de seguimiento cuando sobre tiempo. Las respuestas de ejemplo y los criterios están en la página de preguntas técnicas.

- 2. ¿Cómo decide FastAPI si un parámetro viene de la ruta, de la query string o del cuerpo?
- 3. ¿Cuándo responde una API 404, 409 y 422? Da un ejemplo de cada uno.
- 6. ¿Qué es una dependencia en FastAPI, y por qué no simplemente llamar a la función dentro de la ruta?

[Preguntas de entrevista técnica](../../questions/README.es.md)

## 3. Revisión de código

Lee este código en voz alta y di qué cambiarías, empezando por el problema más importante. Los imports se omitieron.

```python
products = [{"sku": "CBL-001", "name": "Cable", "cost_cents": 700}]


@app.post("/products")
def create_product(product: dict):
    products.append(product)
    return product


@app.get("/products/{sku}")
def read_product(sku: str):
    for product in products:
        if product["sku"] == sku:
            return product
    return {"error": "not found"}
```

## 4. Diseño

La tienda quiere registrar los proveedores de cada producto. Di qué operaciones crearías, con la dirección, el método, el cuerpo y el estado de cada respuesta.

## 5. Tus preguntas

Prepara dos preguntas sobre el equipo, las pruebas, la publicación de cambios o los primeros meses de trabajo.

## Para quien entrevista: criterios

Da a cada criterio 0 puntos cuando no apareció, 1 cuando apareció con ayuda o sin un motivo, y 2 cuando la persona candidata lo explicó sin ayuda. En las preguntas técnicas, usa los tres criterios de cada una, en la página indicada.

Cada respuesta de ejemplo es una buena respuesta, no la única. Da los puntos por los criterios, y acepta otra solución con un buen motivo. Las historias y los números son ejemplos: la persona candidata cuenta los suyos.

### 1. Presentación

- Explica la API con palabras sencillas, dentro del tiempo
- Separa el trabajo propio del trabajo de otros

**Respuesta de ejemplo:**

- Estudio desarrollo back-end. Mi proyecto principal es una pequeña API, en FastAPI, que controla el stock de una tienda: lista los productos, registra otros nuevos y cambia las cantidades.
- Lo hice con otra persona del curso. Esa persona creó las tablas, y yo escribí las operaciones, la validación de la entrada y las pruebas.
- Aprendí a probar también los errores. Mi primera versión aceptaba una cantidad negativa, y una prueba lo mostró. Ahora el modelo la rechaza con 422.

### 3. Revisión de código

- El cuerpo es un dict sin validación: un producto sin `sku` se guarda y después causa un error 500
- Un producto que no existe se responde con 200 en lugar de 404
- La creación responde 200, en lugar de 201 con `Location`
- El mismo SKU se puede crear dos veces, en lugar de dar 409
- La respuesta muestra el costo del producto; un modelo de salida lo ocultaría

**Respuesta de ejemplo:**

- El problema más importante es la entrada: `product: dict` acepta cualquier objeto JSON. Un producto sin `sku` se guarda, y después `product["sku"]` lanza `KeyError`, así que la lectura de otros productos responde 500. Yo crearía un modelo `ProductIn` con los campos obligatorios, sus límites y `extra="forbid"`.
- Después, la respuesta muestra `cost_cents`, que es interno. Yo usaría un modelo de salida sin el costo, `ProductOut`, como tipo de retorno de las dos operaciones.
- Un producto que no existe se responde con 200 y un error en el cuerpo, así que el cliente piensa que funcionó. Yo usaría `raise HTTPException(404, "Product not found.")`.
- En la creación, yo respondería 201 con `Location: /products/{sku}`, y 409 cuando el SKU ya existe. Hoy el segundo producto con el mismo SKU se guarda, pero nadie puede leerlo.
- Por último, la lista está en la memoria del proceso: los productos desaparecen cuando se reinicia. Eso basta para un ejercicio; una API real necesita una base de datos, con una restricción de unicidad en el SKU.

### 4. Diseño

- Usa sustantivos en las direcciones y los métodos correctos
- Da el estado del éxito y de al menos dos errores
- Define qué campos son obligatorios y sus límites

**Respuesta de ejemplo:**

- Supongo que un proveedor puede vender muchos productos y un producto puede tener muchos proveedores. Por eso registraría al proveedor una vez y después lo vincularía a cada producto.
- `POST /suppliers` con `{"code": "ACM", "name": "Acme Cables"}` responde 201 con `Location: /suppliers/ACM`. Los dos campos son obligatorios: el código tiene tres letras mayúsculas y el nombre tiene de 1 a 80 caracteres. Un cuerpo inválido recibe 422 y un código repetido recibe 409.
- `GET /products/{sku}/suppliers` responde 200 con la lista, que puede estar vacía, y 404 cuando el producto no existe.
- `PUT /products/{sku}/suppliers/{code}` crea el vínculo, sin cuerpo, y responde 204. Elegí PUT porque el cliente conoce la dirección y puede repetir la solicitud sin crear un segundo vínculo. Un producto o un proveedor que no existe recibe 404.
- `DELETE /products/{sku}/suppliers/{code}` elimina solo el vínculo y responde 204, o 404 cuando no hay vínculo. El proveedor sigue registrado.

### 5. Tus preguntas

- Hace preguntas que muestran interés en cómo trabaja el equipo

**Respuesta de ejemplo:**

- ¿Cómo sería un buen primer mes para la persona en este puesto, y quién revisaría mi código?
- ¿Qué pruebas se ejecutan antes de que un cambio llegue a producción, y qué hacen cuando una de ellas falla?
- Estas preguntas son buenas porque las respuestas muestran cómo trabaja el equipo, y no están en el sitio de la empresa.

## Evaluación

Suma los puntos y escribe una cosa que salió bien y una para practicar. Con menos de la mitad de los puntos, estudia las lecciones de la parte más débil. Entre la mitad y el 80%, repite la entrevista en unos días, con otra persona. Por encima del 80%, prueba el siguiente nivel o un tema nuevo. El máximo aquí es de 40 puntos. Los puntos los dan personas: ningún programa y ninguna IA evalúa la entrevista, y el total no predice el resultado de una real.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Preguntas de entrevista técnica](../../questions/README.es.md) · [Siguiente: Simulacro de entrevista Mid-level](../mid/README.es.md)
