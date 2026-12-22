# Production Readiness Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar la preparación de seguridad, rendimiento, pruebas y contrato sin un despliegue real

## Prerrequisitos

[Secretos, límites de tasa y hardening](../../modules/m06/secrets-and-hardening/README.es.md), [Workers, concurrencia y límites](../../modules/m08/workers-and-concurrency/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio. Nivel recomendado: Senior.

## Escenario

Alguien dice que el servicio está listo para producción, porque funciona en su computadora. Tú haces la revisión. Encuentra lo que saldría mal, ordénalo por riesgo, corrígelo y di si lo apruebas. No se despliega nada en este proyecto.

## Instrucciones

Trabaja en la carpeta `projects/production-readiness-review/start`. El archivo `test_project.py` es fijo: no lo cambies.

1. Lee `start/main.py` antes de ejecutar las pruebas y escribe lo que encuentres. Para cada problema, anota la evidencia, la consecuencia, la gravedad y la corrección.
2. Mira cuatro áreas: seguridad, rendimiento, pruebas y contrato. Solo después de eso compara tus notas con los nombres de las pruebas fijas.
3. Lee las configuraciones `INVENTORY_ADMIN_KEY`, `INVENTORY_ALLOWED_ORIGINS` e `INVENTORY_DATABASE_URL` del parámetro `environment`. Sin una clave de al menos 32 caracteres, lanza `RuntimeError`.
4. Corrige la búsqueda, los límites, la validación, la respuesta para un duplicado y el error inesperado.
5. Deja fuera de los logs los headers y la query de cada solicitud.
6. Crea `/ready`, que comprueba la base de datos, y mantén `/health` independiente de ella. Crea las tablas en el lifespan.
7. Haz que el proveedor lento deje de bloquear las otras solicitudes.
8. Termina la revisión con la decisión: aprobado, aprobado con condiciones o rechazado, y lo que todavía hay que comprobar en un entorno real.

## Resultados esperados

Antes del trabajo, las pruebas fijas terminan con este resumen:

```text
11 failed
```

Ninguna prueba pasa al principio, aunque todas las rutas responden. Un servicio que funciona no es lo mismo que un servicio listo.

Cuando el proyecto esté listo, todas pasan. La solución de referencia termina con este resumen:

```text
11 passed
```

## Validación

Ejecuta las pruebas fijas de tu trabajo desde la carpeta del repositorio, después de cada paso:

```bash
python -m pytest -q projects/production-readiness-review/start
```

Las pruebas comprueban las correcciones, no tu revisión. Evalúa la revisión con la rúbrica o con otra persona.

Mira `projects/production-readiness-review/solution` solo después de terminar. Es una respuesta posible, no la única. Para ejecutar sus pruebas:

```bash
python -m pytest -q projects/production-readiness-review/solution
```

## Rúbrica

Evalúa tu propio trabajo. Da los puntos completos solo cuando puedas mostrar la evidencia. Desde 80 puntos, con todas las pruebas fijas aprobadas, el proyecto está listo.

| Criterio | Puntos |
|---|---:|
| Todas las pruebas fijas pasan, sin cambios en los archivos fijos | 40 |
| La revisión tiene evidencias y un orden por riesgo, no solo una lista de opiniones | 15 |
| Cada corrección resuelve la causa, y se eligió el cambio más pequeño | 15 |
| Los límites de la revisión son claros: lo que no se verificó y cómo verificarlo | 15 |
| La decisión se deriva de las evidencias | 15 |

## Seguridad

La aplicación en `start` tiene errores a propósito. Nunca la publiques ni copies partes de ella. Su clave es ficticia.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Versioned Public Contract](../versioned-public-contract/README.es.md)
