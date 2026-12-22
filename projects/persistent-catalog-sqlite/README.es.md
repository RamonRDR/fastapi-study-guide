# Persistent Catalog with SQLite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Persistir el catálogo en SQLite con SQLAlchemy 2.x sin cambiar el contrato de la API

## Prerrequisitos

[De objetos ORM a modelos de respuesta](../../modules/m05/orm-to-response-models/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio. Nivel recomendado: Junior.

## Escenario

El catálogo funciona, pero un reinicio pierde todo. Hay clientes que ya lo usan, así que las respuestas no pueden cambiar: solo cambia el lugar donde están los datos.

## Instrucciones

Trabaja en la carpeta `projects/persistent-catalog-sqlite/start`. El archivo `test_project.py` es fijo: no lo cambies.

1. Abre `start/main.py`. Las pruebas llaman a `create_app(database_url)`, así que conserva esa función y su parámetro.
2. Crea los modelos de SQLAlchemy para las tablas `product` y `tag`. Un producto tiene varias etiquetas, y su orden no cambia.
3. Crea las tablas en el lifespan y da a cada solicitud su propia sesión mediante una dependencia.
4. Cambia cada ruta para usar la base de datos. Conserva los mismos estados, campos y mensajes.
5. Deja que la base de datos proteja los datos: un SKU único y una cantidad que nunca es negativa.
6. Registra un movimiento con un `UPDATE` que calcula en la base de datos, para que dos solicitudes al mismo tiempo no pierdan stock.

## Resultados esperados

Antes del trabajo, las pruebas fijas terminan con este resumen:

```text
2 failed, 5 passed
```

Cinco pruebas pasan al principio, porque describen el contrato que no puede cambiar. Las dos que fallan tratan de datos que sobreviven y de reglas en la base de datos.

Cuando el proyecto esté listo, todas pasan. La solución de referencia termina con este resumen:

```text
7 passed
```

## Validación

Ejecuta las pruebas fijas de tu trabajo desde la carpeta del repositorio, después de cada paso:

```bash
python -m pytest -q projects/persistent-catalog-sqlite/start
```

Inicia también la aplicación, crea un producto, reiníciala y lee el producto de nuevo.

Mira `projects/persistent-catalog-sqlite/solution` solo después de terminar. Es una respuesta posible, no la única. Para ejecutar sus pruebas:

```bash
python -m pytest -q projects/persistent-catalog-sqlite/solution
```

## Rúbrica

Evalúa tu propio trabajo. Da los puntos completos solo cuando puedas mostrar la evidencia. Desde 80 puntos, con todas las pruebas fijas aprobadas, el proyecto está listo.

| Criterio | Puntos |
|---|---:|
| Todas las pruebas fijas pasan, sin cambios en los archivos fijos | 40 |
| Los modelos de la base de datos y del contrato están separados | 15 |
| La base de datos rechaza datos inválidos incluso sin la aplicación | 15 |
| Cada sesión se cierra, y un error deshace la transacción | 15 |
| La lista lee las etiquetas sin una consulta por producto | 15 |

## Seguridad

El archivo `inventory-project.db` es una base de datos de práctica, ignorada por Git. Bórralo cuando quieras empezar de nuevo.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Validation & Error Contract](../validation-error-contract/README.es.md) · [Siguiente: Authenticated Inventory](../authenticated-inventory/README.es.md)
