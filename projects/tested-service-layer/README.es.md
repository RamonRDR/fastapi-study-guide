# Tested Service Layer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Cubrir la capa de servicio y los endpoints con TestClient, sobrescritura de dependencias y una base de datos aislada

## Prerrequisitos

[Separar rutas, servicios y repositorios](../../modules/m03/service-layer/README.es.md), [Probar con una base de datos aislada](../../modules/m07/database-tests/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio. Nivel recomendado: Semi-senior.

## Escenario

Las reservas funcionan, pero nadie se atreve a cambiarlas, porque no hay pruebas. Esta vez la aplicación está lista y es correcta. Tu trabajo es escribir pruebas que notarían un error.

## Instrucciones

Trabaja en la carpeta `projects/tested-service-layer/start`. El archivo `test_project.py` es fijo: no lo cambies.

1. Lee `start/service.py` y `start/main.py`. No los cambies.
2. Escribe tus pruebas en `start/test_reservations.py`.
3. Da a cada prueba una base de datos aislada en memoria, con productos conocidos.
4. Prueba el servicio directamente, con un notificador falso que guarda los avisos que recibe.
5. Prueba las rutas con `TestClient` y `dependency_overrides`. Limpia las sustituciones al final.
6. Busca los límites: la última unidad, una unidad de más, cero y el punto exacto en que empieza el aviso.
7. Prueba dos reservas al mismo tiempo, sin hilos: una sesión lee el producto y lo guarda en una variable, otra sesión reserva, y entonces la primera reserva.
8. Ejecuta las pruebas fijas. Copian la aplicación a una carpeta temporal, ponen un error cada vez y comprueban que tus pruebas fallan.

## Resultados esperados

Antes del trabajo, las pruebas fijas terminan con este resumen:

```text
9 failed, 2 passed
```

Las dos pruebas que pasan al principio solo dicen que la prueba de ejemplo funciona. Las otras nueve son errores que ninguna prueba nota todavía.

Cuando el proyecto esté listo, todas pasan. La solución de referencia termina con este resumen:

```text
22 passed
```

Tus pruebas cambian ese número: las diez pruebas fijas deben pasar, además de las tuyas.

## Validación

Ejecuta las pruebas fijas de tu trabajo desde la carpeta del repositorio, después de cada paso:

```bash
python -m pytest -q projects/tested-service-layer/start
```

Pon también un error tuyo en la aplicación, mira cómo fallan tus pruebas y deshaz el cambio.

Mira `projects/tested-service-layer/solution` solo después de terminar. Es una respuesta posible, no la única. Para ejecutar sus pruebas:

```bash
python -m pytest -q projects/tested-service-layer/solution
```

## Rúbrica

Evalúa tu propio trabajo. Da los puntos completos solo cuando puedas mostrar la evidencia. Desde 80 puntos, con todas las pruebas fijas aprobadas, el proyecto está listo.

| Criterio | Puntos |
|---|---:|
| Todas las pruebas fijas pasan, sin cambios en los archivos fijos | 40 |
| Cada prueba tiene un motivo para fallar, y su nombre dice cuál | 15 |
| Las pruebas no dependen del orden, del tiempo ni de la base de datos real | 15 |
| El objeto falso sustituye solo lo que es externo | 15 |
| Se comprueban el estado, el cuerpo y los datos guardados, no solo el estado | 15 |

## Seguridad

Las sustituciones y la base de datos en memoria mantienen las pruebas lejos de datos reales. Nunca apuntes una suite de pruebas a una base de datos que alguien usa.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Migrations & Data Evolution](../migrations-data-evolution/README.es.md) · [Siguiente: Versioned Public Contract](../versioned-public-contract/README.es.md)
