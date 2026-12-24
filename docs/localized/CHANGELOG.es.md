# Changelog

[English](../../CHANGELOG.md) · [Português](CHANGELOG.pt-BR.md) · [Español](CHANGELOG.es.md)

## No publicado

- Actualización del Learning Hub: el bloque del hub en el README ahora también enlaza Software Testing, y el [registro de guías relacionadas](../specs/learning-hub-foundation/related-guides.es.md) cubre esa guía. Las lecciones, los catálogos, las tags y las releases no cambian.

## 1.1.0

[Notas de la release](../releases/v1.1.0.es.md)

- Simulacros de entrevista: cada parte de los tres simulacros que el banco de preguntas no responde ahora tiene una respuesta de ejemplo, en los tres idiomas, en la sección para quien entrevista. Las tareas, el código, los criterios y los tiempos no cambian.
- CI: se ejecuta solo en Ubuntu y Windows. El job de macOS y la ejecución semanal se eliminaron, porque muchas veces GitHub no tenía un runner de macOS disponible ([ADR-0010](../adr/0010-platform-compatibility.es.md)). macOS ya no se verifica. Las lecciones no cambian.
- Integración con el Learning Hub: la guía está registrada en el Learning Hub, y las otras guías y el perfil del mantenedor tienen enlaces a ella. El README tiene un enlace a un nuevo [registro de guías relacionadas](../specs/learning-hub-foundation/related-guides.es.md), que relaciona sus temas con las otras cinco guías. Las lecciones y los catálogos no cambian.

## 1.0.0

[Notas de la release](../releases/v1.0.0.es.md)

La primera versión tiene el currículo completo en tres idiomas, el Inventory Service y sus carpetas de práctica, los proyectos, la referencia, las evaluaciones, el contrato de integración y la identidad visual V1.

### Historial de desarrollo

- Versión 1.0.0 publicada el 2026-12-23 (`d1bb4a7`). El lock de referencia ahora apunta a la release.
- Candidato del Sprint 21: notas de la release en tres idiomas, con los números comparados con el currículo, y la versión en el README; ningún cambio en el currículo.
- Sprint 20 fusionado (`126aba1`).
- Candidato del Sprint 20: README en el estándar del Learning Hub en tres idiomas, una página generada con las 106 entradas y una comprobación sin conexión de títulos, enlaces, conteos y versiones; ninguna dependencia nueva.
- Sprint 19 fusionado (`38cf858`).
- Candidato del Sprint 19: identidad visual V1, con un rayo rosa elegido por el mantenedor, 22 archivos originales, 21 badges compartidos y una comprobación sin conexión de archivos, origen y números de la tarjeta; ninguna dependencia nueva.
- Sprint 18 fusionado (`022fcc1`).
- Candidato del Sprint 18: revisión final del currículo en los tres idiomas, con cuatro correcciones en las lecciones (una de ellas sobre CORS con credenciales), y una comprobación de solo lectura de idiomas, direcciones y texto sin terminar en el CI; ninguna dependencia nueva.
- Sprint 17 fusionado (`7799a14`).
- Candidato del Sprint 17: contrato de integración con el Learning Hub 1.0.0, schema del lock de revisión, un consumidor de solo lectura que comprueba un commit fijado sin ejecutarlo, y pruebas locales de rollback; sin cambios en el currículo y ninguna dependencia nueva.
- Sprint 16 fusionado (`211588b`).
- Candidato del Sprint 16: tres entrevistas simuladas de 30, 45 y 60 minutos con cronogramas, revisiones de código y rúbricas, en tres idiomas; las 106 entradas planificadas están publicadas; ninguna dependencia nueva.
- Sprint 15 fusionado (`d2702b1`).
- Candidato del Sprint 15: 24 preguntas de entrevista técnica con respuestas de ejemplo, rúbricas para autoevaluación y preguntas de seguimiento, en tres idiomas; ninguna dependencia nueva.
- Sprint 14 fusionado (`6d7386b`).
- Candidato del Sprint 14: 36 preguntas de quiz con corrección determinista y 12 desafíos comprobados con casos fijos, en tres idiomas; ninguna dependencia nueva.
- Sprint 13 fusionado (`9b31daf`).
- Candidato del Sprint 13: la referencia de FastAPI del M11, con 100 entradas en 12 categorías y tres idiomas (36 archivos), generada de un solo catálogo, con ejemplos ejecutados; ninguna dependencia nueva.
- Sprint 12 fusionado (`6644b47`).
- Candidato del Sprint 12: ocho proyectos prácticos del M10 en tres idiomas (24 archivos), con carpetas start y solution, pruebas fijas, rúbricas y un smoke de proyectos; ninguna dependencia nueva.
- Sprint 11 fusionado (`4622ec2`).
- Candidato del Sprint 11: siete lecciones del M09 en tres idiomas (21 archivos), con carpetas de ejemplos, start y solution y casos fijos; ninguna dependencia nueva.
- Sprint 10 fusionado (`8755314`).
- Candidato del Sprint 10: siete lecciones del M08 en tres idiomas (21 archivos), con carpetas de ejemplos, start y solution y casos fijos; ninguna dependencia nueva.
- Sprint 09 fusionado (`0dc1dd4`).
- Candidato del Sprint 09: siete lecciones del M07 en tres idiomas (21 archivos), con carpetas de ejemplos, start y solution y casos fijos; httpx2 2.18.1 y pytest 9.2.0 entran en el lock con hashes, y el smoke de lecciones ejecuta los comandos de prueba fijos.
- Sprint 08 fusionado (`f7797d0`).
- Candidato del Sprint 08: nueve lecciones del M06 en tres idiomas (27 archivos), con carpetas de ejemplos, start y solution y casos fijos; PyJWT 2.15.1, pwdlib 0.4.2 con argon2-cffi 25.1.0 y python-multipart 0.0.37 entran en el lock con hashes, y el smoke de lecciones sigue el token de cada inicio de sesión.
- Sprint 07 fusionado (`97a3e76`).
- Candidato del Sprint 07: nueve lecciones del M05 en tres idiomas (27 archivos), con carpetas de ejemplos, start y solution y casos fijos; SQLAlchemy 2.1.10 y Alembic 1.20.1 entran en el lock con hashes, y el smoke de lecciones ejecuta comandos fijos de migración en archivos SQLite desechables.
- macOS sale de los checks obligatorios: se ejecuta semanalmente en `main` y manualmente antes de cada release; los pull requests y `main` se ejecutan en Ubuntu y Windows (ADR-0010).
- Sprint 06 fusionado (`c6a541d`).
- Candidato del Sprint 06: siete lecciones del M04 en tres idiomas (21 archivos), con carpetas de ejemplos, start y solution y casos fijos; el smoke de lecciones también lee valores de headers desde archivos de solicitud. Ninguna dependencia cambia.
- Sprint 05 fusionado (`5f7fec3`).
- Candidato del Sprint 05: siete lecciones del M03 en tres idiomas (21 archivos), con carpetas de ejemplos, start y solution y casos fijos; ninguna dependencia cambia.
- Sprint 04 fusionado (`18a43f3`).
- Candidato del Sprint 04: nueve lecciones del M02 en tres idiomas (27 archivos), con carpetas de ejemplos, start y solution y casos fijos; ninguna dependencia cambia.
- Sprint 03 fusionado (`b95bb35`).
- Candidato del Sprint 03: ocho lecciones del M01 en tres idiomas (24 archivos), con carpetas de ejemplos, start y solution y casos fijos; un smoke de lecciones único para todos los módulos a partir del M01.
- Sprint 02 fusionado (`421aa35`).
- Candidato del Sprint 02: ocho lecciones del M00 en tres idiomas (24 archivos), carpetas start y solution del M00, smoke fijo del M00 con urllib y curl, pruebas de publicación y de las lecciones; estado de la guía in-progress.
- Sprint 01D fusionado (`5f7b009`); Sprint 01 completado.
- Candidato del Sprint 01D: manifiesto planificado del currículo (13 módulos, 106 entradas), schema, validador del currículo y fixtures negativas, contratos preliminares, esqueleto de solo lectura del Inventory Service 0.1.0 con casos fijos de contrato.
- Sprint 01B fusionado (`5d2149c`, reescrito como `f721db4`); checks obligatorios estrictos del Sprint 01C configurados.
- Candidato del Sprint 01B: documentos de fundación, diez ADRs, configuración del repositorio, validador y pruebas de bootstrap, lock de dependencias con hashes, smoke fijo de FastAPI en loopback y CI en Ubuntu, Windows y macOS. Ninguna release ni tag creada.
