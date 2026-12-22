# Authenticated Inventory

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Proteger el Inventory Service con contraseñas en hash, tokens y scopes

## Prerrequisitos

[Scopes y autorización por roles](../../modules/m06/scopes-and-roles/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio. Nivel recomendado: Semi-senior.

## Escenario

Hoy, cualquier persona que llega a la API puede cambiar el stock. La tienda tiene dos personas: Ana, gerente, lee y cambia; Bruno, visualizador, solo lee.

## Instrucciones

Trabaja en la carpeta `projects/authenticated-inventory/start`. El archivo `test_project.py` es fijo: no lo cambies.

1. Lee `start/users.py`. Tiene las personas ficticias y solo los hashes de sus contraseñas. Las contraseñas de práctica son `practice-password-ana` y `practice-password-bruno`.
2. Crea `POST /token` con el formulario de contraseña de OAuth2. Una contraseña incorrecta y un usuario desconocido reciben el mismo 401.
3. Devuelve un token firmado que dura como máximo una hora, con la persona en `sub`, y responde con `Cache-Control: no-store`.
4. Da a cada rol sus scopes: `stock:read` para quien visualiza y también `stock:write` para quien gestiona. Un login nunca da más de lo que permite el rol.
5. Protege `GET /stock` y `PUT /stock/{sku}`. Sin un token válido, la respuesta es 401 con `WWW-Authenticate`; sin el scope, 403.
6. Comprueba la persona en cada solicitud, para que alguien desactivado pierda el acceso al momento.
7. Lee la clave de firma de `INVENTORY_SECRET_KEY` y genera una aleatoria cuando no esté definida.

## Resultados esperados

Antes del trabajo, las pruebas fijas terminan con este resumen:

```text
10 failed
```

Ninguna prueba pasa al principio: todavía no hay login, y las rutas están abiertas.

Cuando el proyecto esté listo, todas pasan. La solución de referencia termina con este resumen:

```text
10 passed
```

## Validación

Ejecuta las pruebas fijas de tu trabajo desde la carpeta del repositorio, después de cada paso:

```bash
python -m pytest -q projects/authenticated-inventory/start
```

Usa también el botón Authorize de `/docs` con cada persona y compara lo que pueden hacer.

Mira `projects/authenticated-inventory/solution` solo después de terminar. Es una respuesta posible, no la única. Para ejecutar sus pruebas:

```bash
python -m pytest -q projects/authenticated-inventory/solution
```

## Rúbrica

Evalúa tu propio trabajo. Da los puntos completos solo cuando puedas mostrar la evidencia. Desde 80 puntos, con todas las pruebas fijas aprobadas, el proyecto está listo.

| Criterio | Puntos |
|---|---:|
| Todas las pruebas fijas pasan, sin cambios en los archivos fijos | 40 |
| La clave nunca está en el código, y una clave corta se rechaza | 15 |
| Las respuestas no dicen si un usuario existe | 15 |
| El permiso se comprueba en el servidor en cada ruta, y es fácil proteger rutas nuevas | 15 |
| No hay nada privado en el token ni en los logs | 15 |

## Seguridad

Las personas, contraseñas y hashes son ficticias y públicas: nunca las uses en otro lugar. Un sistema real también necesita HTTPS y un límite de intentos de login.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Persistent Catalog with SQLite](../persistent-catalog-sqlite/README.es.md) · [Siguiente: Migrations & Data Evolution](../migrations-data-evolution/README.es.md)
