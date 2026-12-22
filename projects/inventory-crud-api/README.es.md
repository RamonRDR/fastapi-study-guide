# Inventory CRUD API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir los endpoints CRUD del Inventory Service con reglas de negocio, pruebas fijas y rúbrica

## Prerrequisitos

[Actualizaciones parciales con PATCH](../../modules/m02/partial-updates/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio. Nivel recomendado: Junior.

## Escenario

La tienda ficticia controla los productos en papel. Necesita una API para registrar productos, anotar lo que entra y sale y ver lo que se está acabando. En este proyecto, todo queda en memoria.

## Instrucciones

Trabaja en la carpeta `projects/inventory-crud-api/start`. El archivo `test_project.py` es fijo: no lo cambies.

1. Abre `start/main.py`. Tiene un diccionario llamado `products` y la ruta de salud. Conserva los dos.
2. Crea `POST /products` con `sku`, `name` y `min_quantity`. Un producto nuevo empieza con cantidad 0. Responde 201 con el header `Location` y 409 cuando el SKU ya exista.
3. Crea `GET /products/{sku}` y `GET /products`, en orden de SKU, con `limit`, `offset` y el filtro `low_stock`, que muestra los productos por debajo del mínimo.
4. Crea `PATCH /products/{sku}` para el nombre y el mínimo. Cambia solo los campos enviados y rechaza null.
5. Crea `POST /products/{sku}/movements` con `change`: positivo para una entrada, negativo para una salida. El stock nunca baja de cero: responde 409. Un cambio igual a cero es un dato inválido.
6. Crea `DELETE /products/{sku}`. Solo se puede borrar un producto sin stock.

## Resultados esperados

Antes del trabajo, las pruebas fijas terminan con este resumen:

```text
12 failed, 1 passed
```

Una prueba ya pasa, porque una dirección desconocida también responde 404. No demuestra que tu ruta esté bien.

Cuando el proyecto esté listo, todas pasan. La solución de referencia termina con este resumen:

```text
13 passed
```

## Validación

Ejecuta las pruebas fijas de tu trabajo desde la carpeta del repositorio, después de cada paso:

```bash
python -m pytest -q projects/inventory-crud-api/start
```

Abre también `/docs`, crea un producto allí y lee las respuestas como lo haría un cliente.

Mira `projects/inventory-crud-api/solution` solo después de terminar. Es una respuesta posible, no la única. Para ejecutar sus pruebas:

```bash
python -m pytest -q projects/inventory-crud-api/solution
```

## Rúbrica

Evalúa tu propio trabajo. Da los puntos completos solo cuando puedas mostrar la evidencia. Desde 80 puntos, con todas las pruebas fijas aprobadas, el proyecto está listo.

| Criterio | Puntos |
|---|---:|
| Todas las pruebas fijas pasan, sin cambios en los archivos fijos | 40 |
| Cada error tiene el estado correcto: 404, 409 o 422 | 15 |
| Los modelos de entrada y de respuesta están separados, y la cantidad solo cambia con movimientos | 15 |
| Las reglas están en un solo lugar, sin código repetido | 15 |
| Los nombres y los mensajes son claros para otra persona | 15 |

## Seguridad

La API no tiene login, así que ejecútala solo en 127.0.0.1. Usa productos ficticios.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Siguiente: Validation & Error Contract](../validation-error-contract/README.es.md)
