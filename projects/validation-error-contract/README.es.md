# Validation & Error Contract

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar validación estricta y un contrato de error consistente en todo el Inventory Service

## Prerrequisitos

[Un contrato de error consistente](../../modules/m04/error-contract/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio. Nivel recomendado: Junior.

## Escenario

Dos equipos usan la API y se quejan de lo mismo: cada error tiene un formato distinto, y se aceptan datos incorrectos. Vas a definir qué es válido y a dar un solo formato a todos los errores.

## Instrucciones

Trabaja en la carpeta `projects/validation-error-contract/start`. El archivo `test_project.py` es fijo: no lo cambies.

1. Abre `start/main.py`. Las rutas funcionan, pero aceptan casi todo.
2. Haz estricto el modelo del producto nuevo: SKU con tres letras, un guion y tres números; nombre de 1 a 80 caracteres, sin espacios alrededor; cantidad como entero de verdad, de 0 a 100000; ningún campo desconocido.
3. Responde todos los errores como `application/problem+json`, con exactamente estos campos: `type`, `title`, `status`, `detail`, `code` y `errors`.
4. Usa los códigos `invalid_data`, `product_not_found`, `duplicate_sku` y `unexpected_error`. En los errores del framework, usa el nombre del estado, como `method_not_allowed`.
5. En los datos inválidos, `errors` lista el `field`, como `body.sku`, y el `code` que da Pydantic. Nunca repitas el valor rechazado.
6. Conserva la ruta `/reports/stock-value` como está. Falla a propósito, y el cliente no debe ver el motivo.
7. Documenta los errores de cada ruta en OpenAPI con un solo modelo y el media type `application/problem+json`.

## Resultados esperados

Antes del trabajo, las pruebas fijas terminan con este resumen:

```text
11 failed, 1 passed
```

La prueba que pasa al principio protege el producto válido. Debe seguir pasando mientras haces las reglas más estrictas.

Cuando el proyecto esté listo, todas pasan. La solución de referencia termina con este resumen:

```text
12 passed
```

## Validación

Ejecuta las pruebas fijas de tu trabajo desde la carpeta del repositorio, después de cada paso:

```bash
python -m pytest -q projects/validation-error-contract/start
```

Envía también un JSON roto a mano y lee la respuesta: debe tener el mismo formato.

Mira `projects/validation-error-contract/solution` solo después de terminar. Es una respuesta posible, no la única. Para ejecutar sus pruebas:

```bash
python -m pytest -q projects/validation-error-contract/solution
```

## Rúbrica

Evalúa tu propio trabajo. Da los puntos completos solo cuando puedas mostrar la evidencia. Desde 80 puntos, con todas las pruebas fijas aprobadas, el proyecto está listo.

| Criterio | Puntos |
|---|---:|
| Todas las pruebas fijas pasan, sin cambios en los archivos fijos | 40 |
| Un cliente puede decidir por el `code`, sin leer el texto | 15 |
| Ninguna respuesta muestra detalles internos ni el valor rechazado | 15 |
| El formato del error se construye en una sola función | 15 |
| Los errores de negocio no dependen de código HTTP dentro de las rutas | 15 |

## Seguridad

Las respuestas de error y los logs pueden llevar datos privados. Envía solo valores ficticios y mira lo que escriben tus handlers.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Inventory CRUD API](../inventory-crud-api/README.es.md) · [Siguiente: Persistent Catalog with SQLite](../persistent-catalog-sqlite/README.es.md)
