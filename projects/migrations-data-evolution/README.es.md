# Migrations & Data Evolution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Evolucionar el esquema con migraciones de Alembic y un relleno de datos seguro

## Prerrequisitos

[Evolucionar datos con seguridad](../../modules/m05/data-evolution/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio. Nivel recomendado: Semi-senior.

## Escenario

Cada producto guarda el nombre de su proveedor como texto, así que el mismo proveedor aparece escrito de formas distintas. La tienda quiere una tabla de proveedores. El servicio no puede parar, y no se puede perder ningún dato.

## Instrucciones

Trabaja en la carpeta `projects/migrations-data-evolution/start`. El archivo `test_project.py` es fijo: no lo cambies.

1. Lee `start/models.py` y la migración 0001. No cambies esa migración: ya se ejecutó.
2. Escribe la migración 0002, que expande: crea `supplier` con nombre único, añade el `supplier_id` opcional en `product` y rellena los dos a partir de `supplier_name`. Quita los espacios alrededor de los nombres y deja los nombres vacíos sin proveedor. Mientras existen las dos columnas, el texto es la fuente de la verdad: la versión nueva del servicio escribe las dos.
3. Escribe la migración 0003, que contrae: enlaza de nuevo cada producto a partir del texto, porque la versión anterior del servicio puede haber creado y cambiado filas mientras tanto, y después elimina `supplier_name`.
4. Escribe el downgrade de las dos, que devuelve el texto.
5. Actualiza los modelos, para que Alembic no encuentre diferencias entre ellos y las migraciones.

## Resultados esperados

Antes del trabajo, las pruebas fijas terminan con este resumen:

```text
8 failed
```

Todas las pruebas fallan al principio, porque la revisión 0002 no existe y faltan las tablas nuevas.

Cuando el proyecto esté listo, todas pasan. La solución de referencia termina con este resumen:

```text
8 passed
```

## Validación

Ejecuta las pruebas fijas de tu trabajo desde la carpeta del repositorio, después de cada paso:

```bash
python -m pytest -q projects/migrations-data-evolution/start
```

Ejecuta también las migraciones una por una en una base de datos de práctica y mira las filas entre ellas.

Mira `projects/migrations-data-evolution/solution` solo después de terminar. Es una respuesta posible, no la única. Para ejecutar sus pruebas:

```bash
python -m pytest -q projects/migrations-data-evolution/solution
```

## Rúbrica

Evalúa tu propio trabajo. Da los puntos completos solo cuando puedas mostrar la evidencia. Desde 80 puntos, con todas las pruebas fijas aprobadas, el proyecto está listo.

| Criterio | Puntos |
|---|---:|
| Todas las pruebas fijas pasan, sin cambios en los archivos fijos | 40 |
| Cada migración puede ejecutarse mientras la versión anterior del servicio sigue funcionando | 15 |
| Repetir la copia no crearía duplicados | 15 |
| El downgrade se probó con datos, y se conocen sus límites | 15 |
| Las restricciones tienen nombre, y la base de datos mantiene válida la relación | 15 |

## Seguridad

Las migraciones de este proyecto se ejecutan solo en archivos SQLite hechos para la práctica. Antes de cambiar datos reales, haz una copia de seguridad y prueba cómo restaurarla.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Authenticated Inventory](../authenticated-inventory/README.es.md) · [Siguiente: Tested Service Layer](../tested-service-layer/README.es.md)
