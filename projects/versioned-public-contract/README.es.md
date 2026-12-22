# Versioned Public Contract

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Publicar un contrato OpenAPI documentado y versionado con un plan de deprecación

## Prerrequisitos

[Pruebas de contrato y de regresión](../../modules/m07/contract-regression-tests/README.es.md), [Deprecación y sunset](../../modules/m09/deprecation/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio. Nivel recomendado: Senior.

## Escenario

Los socios de la tienda ya usan la versión 1. Da el precio como número decimal y no muestra la cantidad. Vas a publicar la versión 2 con un contrato mejor, sin romper a nadie, y a anunciar el fin de la versión 1.

## Instrucciones

Trabaja en la carpeta `projects/versioned-public-contract/start`. El archivo `test_project.py` es fijo: no lo cambies.

1. Lee `start/contract.json`. Es el contrato que revisaron los socios: no lo cambies.
2. Conserva las respuestas de la versión 1 exactamente como están.
3. Crea `/v2/products/{sku}`, con el precio como un objeto con `cents` y `currency`, y con la cantidad.
4. Crea `/v2/products` con `items`, `total`, `limit` de 1 a 100 y `offset`.
5. Marca la versión 1 como obsoleta y envía `Deprecation`, `Sunset` y un `Link` a la sucesora en sus respuestas. El fin llega después del aviso. Usa fechas ficticias.
6. Da operation IDs estables y documenta el resumen, la descripción, las etiquetas, los parámetros, los campos y el 404 de cada operación.
7. Cambia la versión del documento a 2.0.0.
8. Escribe, para los socios, un plan corto con las fechas, lo que cambia y cómo migrar.

## Resultados esperados

Antes del trabajo, las pruebas fijas terminan con este resumen:

```text
6 failed, 2 passed
```

Las dos pruebas que pasan al principio protegen la versión 1. Si una de ellas falla, un socio tendría un problema.

Cuando el proyecto esté listo, todas pasan. La solución de referencia termina con este resumen:

```text
8 passed
```

## Validación

Ejecuta las pruebas fijas de tu trabajo desde la carpeta del repositorio, después de cada paso:

```bash
python -m pytest -q projects/versioned-public-contract/start
```

Lee también `/docs` como alguien que nunca vio la API. El plan del último paso no se prueba: evalúalo con la rúbrica.

Mira `projects/versioned-public-contract/solution` solo después de terminar. Es una respuesta posible, no la única. Para ejecutar sus pruebas:

```bash
python -m pytest -q projects/versioned-public-contract/solution
```

## Rúbrica

Evalúa tu propio trabajo. Da los puntos completos solo cuando puedas mostrar la evidencia. Desde 80 puntos, con todas las pruebas fijas aprobadas, el proyecto está listo.

| Criterio | Puntos |
|---|---:|
| Todas las pruebas fijas pasan, sin cambios en los archivos fijos | 40 |
| Las versiones comparten los datos y las reglas, y solo el contrato es diferente | 15 |
| El plan tiene fechas, una forma de medir quién sigue usando la versión 1 y un ejemplo de migración | 15 |
| El documento responde a las preguntas de un cliente nuevo | 15 |
| Un cambio que rompe el contrato haría fallar una prueba | 15 |

## Seguridad

Un contrato público es una promesa. No documentes rutas ni campos internos y usa solo datos ficticios en los ejemplos.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Tested Service Layer](../tested-service-layer/README.es.md) · [Siguiente: Production Readiness Review](../production-readiness-review/README.es.md)
