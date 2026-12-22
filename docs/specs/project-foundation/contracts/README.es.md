# Contratos preliminares de la fundación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Estado: 0.1.0, aceptado con el squash autorizado del Sprint 01D. No hay ninguna integración activa.

## 1. Manifiesto del currículo

El inventario planificado canónico es el [manifiesto](../../../../curriculum/manifest.json), comprobado contra su [schema](../../../../schemas/curriculum-manifest.schema.json). Tiene 13 módulos (M00–M12) y 106 entradas: 78 lecciones (M00–M09), 8 proyectos (M10), 12 categorías de referencia (M11) y 8 entradas de evaluación (M12).

- Los IDs de las entradas son estables y siguen `mNN.semantic-slug`. No dependen de los títulos traducidos, y cambiar uno exige una migración revisada.
- Los órdenes empiezan en 1, y el orden de las entradas es el orden de navegación. Dentro de un módulo de lecciones, cada lección depende de la anterior, y la primera lección indica su prerrequisito de otro módulo.
- Los prerrequisitos solo apuntan a módulos y entradas anteriores, así que no pueden existir ciclos.
- Los títulos y los objetivos existen en en, pt-BR y es, con el mismo número de objetivos en cada idioma.
- La dificultad (foundational, intermediate, advanced, mixed) y la senioridad recomendada (junior, mid-level, senior, all) son campos separados.
- El estado de la guía es planned cuando ninguna entrada está publicada, in-progress cuando algunas lo están y published cuando todas lo están. Las rutas planificadas quedan reservadas y todavía no pueden existir. Una entrada publicada necesita sus tres archivos versionados y no vacíos, y una lección o un proyecto publicado también necesita la estructura controlada de su tipo, que el validador exige.

## 2. Localización

Una entrada semántica tiene tres rutas reservadas; los idiomas y las variantes de plataforma no multiplican el recuento. Las rutas son rutas POSIX relativas y canónicas. Se rechazan las colisiones sin distinguir mayúsculas, los conflictos entre archivo y directorio y los nombres de dispositivo reservados de Windows. Los archivos públicos nunca tienen enlaces privados de Drive.

## 3. Referencia de FastAPI

12 categorías de referencia con un presupuesto de planificación de 100 entradas lógicas: parámetros de path operations 10, opciones de campos de Pydantic 10, patrones de dependencias 8, clases de respuesta 8, códigos de estado y helpers 8, excepciones y manejadores 8, utilidades de seguridad 9, opciones de aplicación y router 9, middleware 6, utilidades de prueba 8, patrones de SQLAlchemy 8 y opciones de uvicorn 8. Desde el Sprint 13, `reference/catalog.json` es la fuente canónica, y las páginas se generan a partir de él. Cada entrada tiene un ID estable con el formato `category.semantic-slug`, un nombre, una firma, una lección relacionada, un ejemplo ejecutable y la finalidad en los tres idiomas; `object` nombra lo que describe la firma, `options` guarda los valores esperados de un comando de uvicorn, y `onlyHere` marca una entrada que ninguna lección enseña.

## 4. Evaluación

El inventario Standard tiene quizzes 12/12/12, desafíos 4/4/4, preguntas técnicas 8/8/8, proyectos 3/3/2 y mocks 1/1/1 de 30/45/60 minutos, en el orden Junior/Mid-level/Senior. Son 75 registros de evaluación más ocho proyectos, separados de las ocho entradas de navegación de la evaluación. Desde el Sprint 14, `quizzes/bank.json` y `challenges/catalog.json` son las fuentes canónicas, y las páginas se generan a partir de ellos. Los IDs son `quiz.semantic-slug` y `challenge.semantic-slug`; el nivel, la dificultad y la lección relacionada son campos separados. Una pregunta tiene cuatro opciones, una respuesta y, cuando la respuesta se puede ejecutar, su evidencia en `check`. Un desafío tiene escenarios fijos que comparan estado, headers seleccionados y cuerpos JSON de una aplicación que extiende el Inventory Service. Desde el Sprint 15, `interviews/questions/bank.json` es la fuente de las preguntas técnicas, con IDs con el formato `question.semantic-slug`: cada una tiene una respuesta de ejemplo, tres criterios de 0 a 2 puntos y una pregunta de seguimiento. Los puntos los dan personas; ningún campo guarda una nota automática. Desde el Sprint 16, `interviews/mocks/catalog.json` es la fuente de los mocks, con IDs con el formato `mock.level`: cinco partes con minutos, una tarea y criterios; las preguntas técnicas son referencias al banco, y el código para revisar tiene la evidencia de sus defectos en `check`.

## 5. Inventory Service

El [servicio](../../../../inventory-service/app/main.py) 0.1.0 usa el stack de FastAPI fijado y el [conjunto de datos ficticio](../../../../inventory-service/data/inventory.json) 0.1.0, con los mismos productos que la Inventory Practice API del HTTP & API Study Guide. Escucha solo en `127.0.0.1` (puerto predeterminado 8000, `--port` para cambiarlo) y no tiene opción para escuchar en otras interfaces. El conjunto de datos se valida al arrancar y no se escribe nada.

- `GET /health` devuelve `{"status": "ok", "serviceVersion": "0.1.0"}`.
- `GET /products` devuelve `items` y `total`.
- `GET /products/{sku}` devuelve un producto. El SKU debe seguir `^[A-Z]{3}-[0-9]{3}$`.
- Los errores usan `application/problem+json` con `type`, `title`, `status` y `detail`. Un SKU o una ruta desconocidos devuelven `404`. Un SKU inválido devuelve `422` con una lista `errors` que solo tiene `loc` y `type`, porque los mensajes de Pydantic pueden cambiar entre versiones. Otros métodos devuelven `405` con un header `Allow` ordenado.
- `GET /openapi.json` devuelve un OpenAPI 3.1 solo con operaciones de lectura.

Los [casos fijos de contrato](../../../../tests/fixtures/inventory-service/contract-cases.json) se comprueban con `urllib` contra el servicio en ejecución. Los sprints futuros amplían el contrato (escritura, persistencia, paginación, autenticación, pruebas) con cambios de versión revisados. El `TestClient` instalado usa `httpx2`, que entró con su propia aprobación en el módulo de pruebas.

## 6. Compatibilidad

Python 3.12 con el lock con hashes (FastAPI 0.168.4, uvicorn 0.58.0, Pydantic 2.14.4, SQLAlchemy 2.1.10, Alembic 1.20.1, PyJWT 2.15.1, pwdlib 0.4.2 con argon2-cffi 25.1.0, python-multipart 0.0.37, httpx2 2.18.1, pytest 9.2.0). El CI se ejecuta en Ubuntu y Windows, y semanalmente en macOS; otras versiones y plataformas siguen sin verificar hasta que haya evidencia.

## 7. Límites de ejecución

Solo práctica local, con datos ficticios y tokens de ejemplo. Sin APIs de terceros, credenciales reales, permisos de administrador, servicios de pago, Docker o PostgreSQL obligatorios, código de quien estudia ejecutándose en el servidor, simulador, corrector ni entrevistador por IA. Los validadores del mantenedor usan solo la biblioteca estándar de Python, y el evaluador de schema admite un subconjunto documentado de palabras clave y falla cerrado ante las desconocidas.

## 8. Integración con el Learning Hub

Un consumidor independiente y de confianza, con contrato versionado y pin y lock exactos y aprobados. Rechaza IDs inválidos, claves JSON duplicadas, rutas inseguras, symlinks y submódulos, contenido que falta, sobra o cambió, versiones no soportadas y referencias rotas. Nunca ejecuta código del snapshot, conserva el último pin aceptado y prueba el rollback. Desde el Sprint 17, el [contrato de integración 1.0.0](../../learning-hub-foundation/integration-contract.es.md) define el lock y las comprobaciones; no cambia ningún registro, otra guía, sitio ni release.

## Verificación

El CI añade el contrato del currículo a `Repository Quality` y los casos de contrato del Inventory Service a `FastAPI Smoke` en todos los runners. Las fixtures negativas son mutaciones sintéticas, no currículo. Cada PR sigue necesitando revisión en el HEAD exacto, auditoría separada, autorización explícita de squash y verificación posterior al merge.
