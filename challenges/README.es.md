# Desafíos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Resolver 12 desafíos prácticos comprobados con pruebas fijas contra el Inventory Service

## Cómo trabajar

Cada carpeta tiene `start.py`, donde trabajas, y `solution.py`. Tu código extiende la aplicación del Inventory Service, así que sus productos y su formato de error ya están ahí. Trabaja en la raíz del repositorio, con el entorno de la lección sobre el entorno de Python. El verificador carga tu archivo, hace solicitudes fijas con `TestClient` y muestra lo que es diferente. Los datos en memoria empiezan de nuevo en cada escenario.

## Qué se comprueba

Los casos fijos de `challenges/catalog.json` comparan el estado, los headers citados en los requisitos y el cuerpo JSON. En los errores, comparan el estado y el formato `application/problem+json`; el texto del error es tu elección. Hay más de una solución correcta.

## 1. Informe de stock bajo

Junior · Dificultad: Fundamental · Lección: [Parámetros de query, valores por defecto y opcionales](../modules/m01/query-parameters/README.es.md)

La tienda quiere saber qué productos están por agotarse.

Requisitos:

- `GET /reports/low-stock` devuelve una lista de objetos solo con `sku` y `quantity`.
- El query parameter opcional `maximum`, de 0 a 100, es la mayor cantidad del informe. El valor predeterminado es 20.
- La menor cantidad va primero. Con la misma cantidad, usa el orden del SKU.

Comprueba tu solución:

```bash
python -m scripts.challenge low-stock-report
```

[start.py](low-stock-report/start.py) · [Compara con una solución](low-stock-report/solution.py)

## 2. Productos de una categoría

Junior · Dificultad: Fundamental · Lección: [Lanzar HTTPException](../modules/m04/http-exception/README.es.md)

Una página de la tienda muestra una categoría a la vez.

Requisitos:

- `GET /categories/{category}/products` devuelve `category`, `total` y `skus`, una lista en orden alfabético.
- Una categoría sin productos se responde con 404.
- Los nombres se comparan exactamente: `Tools` no es `tools`.

Comprueba tu solución:

```bash
python -m scripts.challenge products-by-category
```

[start.py](products-by-category/start.py) · [Compara con una solución](products-by-category/solution.py)

## 3. Registrar un proveedor

Junior · Dificultad: Intermedia · Lección: [Recibir un cuerpo de solicitud](../modules/m01/request-body-basics/README.es.md)

La tienda necesita registrar a sus proveedores. Guárdalos en memoria.

Requisitos:

- `POST /suppliers` recibe `code`, con exactamente tres letras mayúsculas, y `name`, con 1 a 80 caracteres. Otro campo se rechaza con 422.
- La respuesta es 201 con el proveedor y el header `Location: /suppliers/{code}`.
- Un código que ya existe se responde con 409, y el proveedor guardado no cambia.
- `GET /suppliers/{code}` devuelve el proveedor, o 404.

Comprueba tu solución:

```bash
python -m scripts.challenge create-supplier
```

[start.py](create-supplier/start.py) · [Compara con una solución](create-supplier/solution.py)

## 4. Lista de precios pública

Junior · Dificultad: Intermedia · Lección: [Filtrar la salida con response_model](../modules/m02/response-model/README.es.md)

Los socios reciben los precios, pero no deben ver el stock.

Requisitos:

- `GET /price-list` devuelve objetos solo con `sku` y `price`, en el orden del SKU.
- `price` es un texto en unidades, con dos decimales: 1290 centavos se convierten en `"12.90"`.
- La respuesta tiene el header `Cache-Control: max-age=300`.

Comprueba tu solución:

```bash
python -m scripts.challenge price-list
```

[start.py](price-list/start.py) · [Compara con una solución](price-list/solution.py)

## 5. Catálogo con páginas

Mid-level · Dificultad: Intermedia · Lección: [Paginación, filtros y ordenación](../modules/m04/pagination/README.es.md)

El catálogo va a crecer, así que necesita páginas y un enlace a la siguiente.

Requisitos:

- `GET /catalog` devuelve `items`, los SKU de la página en orden alfabético, y `total`, el número de todos los productos.
- `offset` empieza en 0, que es el valor predeterminado. `limit` va de 1 a 5, y el valor predeterminado es 2.
- Cuando hay una página siguiente, el header `Link` tiene la forma `</catalog?offset=2&limit=2>; rel="next"`. La última página no tiene el header.

Comprueba tu solución:

```bash
python -m scripts.challenge paginated-catalog
```

[start.py](paginated-catalog/start.py) · [Compara con una solución](paginated-catalog/solution.py)

## 6. Lectura condicional

Mid-level · Dificultad: Intermedia · Lección: [Respuestas vacías y condicionales](../modules/m04/conditional-responses/README.es.md)

Los clientes leen el mismo producto muchas veces. No envíes otra vez lo que ya tienen.

Requisitos:

- `GET /catalog/{sku}` devuelve el producto completo, o 404.
- El header `ETag` es `"{sku}-{priceCents}-{quantity}"`, con las comillas dobles.
- Cuando `If-None-Match` tiene ese valor, la respuesta es 304, sin cuerpo y con el mismo `ETag`. El header también puede tener una lista separada por comas, el prefijo `W/`, o `*`.

Comprueba tu solución:

```bash
python -m scripts.challenge conditional-product
```

[start.py](conditional-product/start.py) · [Compara con una solución](conditional-product/solution.py)

## 7. Cambio de stock protegido

Mid-level · Dificultad: Intermedia · Lección: [API keys y headers de seguridad](../modules/m06/api-keys-and-security-headers/README.es.md)

Todos pueden leer el stock, pero solo el sistema del almacén puede cambiarlo.

Requisitos:

- `GET /stock/{sku}` devuelve `sku` y `quantity`, o 404.
- `PUT /stock/{sku}` recibe `quantity`, cero o más, y devuelve el stock nuevo, o 404.
- El cambio exige el header `X-API-Key` con el valor de la variable de entorno `INVENTORY_API_KEY`, que el verificador define. Sin la clave correcta, la respuesta es 401 con `WWW-Authenticate: APIKey`.
- La clave se comprueba primero: un cliente sin ella no descubre si el producto existe o si la cantidad es válida. La excepción es un cuerpo que no es JSON: FastAPI lee el cuerpo antes de las dependencias y responde 422, y el verificador no prueba este caso.

Comprueba tu solución:

```bash
python -m scripts.challenge protected-stock
```

[start.py](protected-stock/start.py) · [Compara con una solución](protected-stock/solution.py)

## 8. Actualización parcial

Mid-level · Dificultad: Intermedia · Lección: [Actualizaciones parciales con PATCH](../modules/m02/partial-updates/README.es.md)

Un editor cambia el nombre o el precio de un producto sin enviar todo.

Requisitos:

- `PATCH /drafts/{sku}` recibe `name`, no vacío, y `priceCents`, cero o más. Los dos son opcionales.
- Solo cambian los campos enviados. La respuesta es el producto completo, o 404.
- `null` y cualquier otro campo, como `quantity`, se rechazan con 422, y nada cambia.
- `GET /drafts/{sku}` devuelve el producto actual. `GET /products/{sku}` no cambia.

Comprueba tu solución:

```bash
python -m scripts.challenge partial-update
```

[start.py](partial-update/start.py) · [Compara con una solución](partial-update/solution.py)

## 9. Pedidos sin duplicados

Senior · Dificultad: Avanzada · Lección: [Transacciones, restricciones y errores de integridad](../modules/m05/transactions-and-integrity/README.es.md)

Un cliente que no recibe respuesta envía el pedido otra vez. El segundo intento no debe descontar el stock dos veces.

Requisitos:

- `POST /orders` recibe `sku` y `quantity`, uno o más, y exige el header `Idempotency-Key`. La respuesta es 201 con `id`, `sku` y `quantity`. El primer `id` es 1.
- La misma clave con el mismo pedido devuelve otra vez la primera respuesta, con el header `Idempotent-Replayed: true`, y el stock no cambia.
- La misma clave con otro pedido se responde con 409. Un producto que no existe da 404, y un pedido mayor que el stock da 409.
- Un pedido rechazado no usa la clave. `GET /stock/{sku}` devuelve solo el número de unidades.

Comprueba tu solución:

```bash
python -m scripts.challenge idempotent-orders
```

[start.py](idempotent-orders/start.py) · [Compara con una solución](idempotent-orders/solution.py)

## 10. Dos personas, un producto

Senior · Dificultad: Avanzada · Lección: [Transacciones, restricciones y errores de integridad](../modules/m05/transactions-and-integrity/README.es.md)

Dos empleados abren el mismo producto y guardan conteos diferentes. El segundo debe saber que el stock cambió.

Requisitos:

- `GET /stock/{sku}` devuelve `quantity` y un `ETag` con la versión del producto. La primera versión es `"1"`, con las comillas dobles.
- `PUT /stock/{sku}` recibe `quantity`, cero o más, y el header `If-Match` con la versión que se leyó. La respuesta tiene la nueva `quantity` y el nuevo `ETag`.
- Sin `If-Match`, la respuesta es 428. Con otra versión, es 412. En los dos casos, nada cambia.
- Cada producto tiene su propia versión. Un producto desconocido da 404.

Comprueba tu solución:

```bash
python -m scripts.challenge optimistic-locking
```

[start.py](optimistic-locking/start.py) · [Compara con una solución](optimistic-locking/solution.py)

## 11. Retirar una operación antigua

Senior · Dificultad: Intermedia · Lección: [Deprecación y sunset](../modules/m09/deprecation/README.es.md)

La versión 1 devuelve el precio como un número decimal. Crea la versión 2 y anuncia el fin de la primera, sin romper a sus clientes.

Requisitos:

- `GET /v1/prices/{sku}` devuelve `sku` y `price`, un número en unidades, como 12.9.
- `GET /v2/prices/{sku}` devuelve `sku`, `priceCents` y `currency`, siempre `EUR`. En las dos versiones, un producto desconocido da 404.
- Las respuestas 200 de la versión 1 tienen `Deprecation: @1767225600` (1 de enero de 2026), `Sunset: Fri, 01 Jan 2027 00:00:00 GMT` y `Link: </v2/prices/{sku}>; rel="successor-version"`, con el SKU de la solicitud. La versión 2 no tiene estos headers.
- En el documento OpenAPI, solo la versión 1 está marcada como `deprecated`.

Comprueba tu solución:

```bash
python -m scripts.challenge deprecated-price
```

[start.py](deprecated-price/start.py) · [Compara con una solución](deprecated-price/solution.py)

## 12. Webhook firmado

Senior · Dificultad: Avanzada · Lección: [Fundamentos de seguridad para APIs](../modules/m06/security-fundamentals/README.es.md)

El sistema del almacén envía un mensaje cuando cuenta el stock. Acepta solo mensajes firmados por él.

Requisitos:

- `POST /webhooks/stock` recibe un cuerpo JSON con `sku` y `quantity`, cero o más, y cambia el stock. La respuesta es 204, sin cuerpo.
- El header `X-Signature` es `sha256=` y el HMAC-SHA256 de los bytes exactos del cuerpo, en hexadecimal. La clave es la variable de entorno `WEBHOOK_SECRET`, que el verificador define.
- Una firma ausente o incorrecta da 401 con `WWW-Authenticate: Signature`, incluso cuando el cuerpo no es válido.
- Con la firma correcta, un cuerpo inválido da 422 y un producto desconocido da 404. `GET /stock/{sku}` devuelve solo el número de unidades.

Comprueba tu solución:

```bash
python -m scripts.challenge signed-webhook
```

[start.py](signed-webhook/start.py) · [Compara con una solución](signed-webhook/solution.py)

## Navegación

[Guía](../docs/localized/README.es.md) · [Anterior: Quiz Senior](../quizzes/senior/README.es.md) · [Siguiente: Preguntas de entrevista técnica](../interviews/questions/README.es.md)
