# Especificación

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta v1.0.0, pública, MIT, ID de la guía `fastapi-study-guide`, paso 06 de la ruta Junior Python Backend. Quien estudia puede crear y ejecutar una aplicación FastAPI localmente; declarar path operations, parámetros y status codes; modelar solicitudes y respuestas con Pydantic v2 y manejar errores de validación; organizar una aplicación con dependencias, routers, settings y lifespan; devolver errores, paginación y cabeceras consistentes; persistir datos con SQLAlchemy 2.x y SQLite y evolucionarlos con migraciones de Alembic; aplicar con seguridad hash de contraseñas, el flujo OAuth2 password, scopes y CORS; probar endpoints con `TestClient` y override de dependencias; elegir entre código síncrono y asíncrono y usar tareas en segundo plano; y personalizar, revisar y versionar el contrato OpenAPI. Evidencia para la ruta: una API CRUD de inventario con reglas de negocio, contratos y persistencia, con seguridad y pruebas básicas desde el inicio. La práctica construye el Inventory Service con el stack de FastAPI fijado en `127.0.0.1`, con SQLite y datos ficticios. Docker, el despliegue y las pruebas avanzadas quedan para sus propias guías; GraphQL y WebSockets se comparan brevemente, no se enseñan a fondo. Sin APIs públicas de terceros en la práctica ni en el CI, credenciales reales, código de quien estudia en el servidor, corrección o entrevistador por IA, servicio de pago, Docker o PostgreSQL obligatorios, ni cambios en las guías existentes.

Arquitectura: el Markdown localizado es la fuente de estudio; un manifiesto estructurado (Sprint 01D) describe IDs estables `mNN.semantic-slug`, orden, objetivos y requisitos previos bajo contratos preliminares. El Inventory Service, el catálogo canónico de referencia (unas 100 entradas lógicas en 12 categorías), los bancos de evaluación, los schemas y los validadores evolucionan en sus propios sprints. Los desafíos se comprueban con pruebas fijas con `TestClient` que comparan status, cabeceras seleccionadas y cuerpos JSON. Las dependencias siguen el ADR-0003: pins exactos, lock con hashes y un job dedicado en el CI. Consumidor confiable e independiente, versiones exactas y lock externo en el Sprint 17; rechazar rutas inseguras, contenido faltante/extra/modificado, claves JSON duplicadas, symlinks/submódulos, versiones no admitidas, IDs inválidos y referencias rotas. Nunca ejecutar código del snapshot; preparar, validar y activar solo pins aprobados; conservar el pin anterior y probar el rollback. Marcar la compatibilidad no verificada y distinguir las evidencias por versión de Python, versión de paquete y sistema.

Standard: 36 quizzes (12/12/12), 12 desafíos (4/4/4), 24 preguntas técnicas (8/8/8), 8 proyectos (3/3/2), 3 mocks (1/1/1; 30/45/60 minutos), en el orden Junior/Mid-level/Senior. 75 registros de evaluación más 8 proyectos; los idiomas y las variantes de plataforma no multiplican el recuento. Dificultad y senioridad recomendada son distintas.

## Currículo planificado

- M00 Primeros pasos y entorno: 8
- M01 Path operations y enrutamiento: 8
- M02 Modelos Pydantic y validación: 9
- M03 Dependencias y estructura de la aplicación: 7
- M04 Errores y respuestas: 7
- M05 Persistencia, ORM y migraciones: 9
- M06 Autenticación, autorización y seguridad: 9
- M07 Pruebas de aplicaciones FastAPI: 7
- M08 Async, tareas en segundo plano y rendimiento: 7
- M09 OpenAPI, contratos y versionado: 7
- M10 Proyectos prácticos: 8
- M11 Referencia de FastAPI: 12
- M12 Práctica y entrevistas técnicas: 8

Total: 106 entradas planificadas (78 lecciones, 8 proyectos, 12 categorías de referencia, 8 capítulos de evaluación), no completadas.

## Proyectos prácticos

- Junior: Inventory CRUD API
- Junior: Validation & Error Contract
- Junior: Persistent Catalog with SQLite
- Mid-level: Authenticated Inventory
- Mid-level: Migrations & Data Evolution
- Mid-level: Tested Service Layer
- Senior: Versioned Public Contract
- Senior: Production Readiness Review

Todos los proyectos usan el Inventory Service y datos ficticios, y requieren instrucciones, resultados esperados, validación y rúbrica. El proyecto de revisión Senior evalúa la preparación sin un despliegue real.
