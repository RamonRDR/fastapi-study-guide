# Sprint 11 · OpenAPI, contratos y versionado

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las siete lecciones del M09 (21 documentos Markdown), publicadas bajo el contrato de currículo 0.1.0, y la práctica en `inventory-service/steps/m09`: `examples` con el código mostrado en cada lección, `start` para quien estudia y `solution` de referencia. No hay ninguna dependencia nueva. Las fechas de obsolescencia y de eliminación son ficticias. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las 28 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia, código y resultados esperados.

## Alcance de la evidencia

Los casos fijos están en `cases.json`. El comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado en `127.0.0.1`, con un puerto efímero, una vez para `urllib` y otra para curl, envía las solicitudes publicadas en orden y compara estado, media type, headers seleccionados y cuerpos exactos. Las pruebas exigen que los comandos, archivos y respuestas mostrados en los tres idiomas sean esos casos y archivos. El Markdown de las lecciones nunca se ejecuta.

Sin verificar: las respuestas de quien estudia a las actividades guiadas, salvo mediante la solución de referencia; Windows PowerShell más allá de la regla documentada de `curl.exe`; y la calidad del texto, que las comprobaciones de estructura no juzgan. Los WebSockets se comprueban con `TestClient`, no a través de uvicorn, y GraphQL se explica sin ejemplo ejecutable.

## Criterios de aceptación

- [x] AC-11.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-11.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-11.03 · Exactamente siete lecciones del M09, 21 archivos localizados
- [x] AC-11.04 · Estructura controlada de lección y navegación validadas
- [x] AC-11.05 · 106 IDs, rutas y dependencias preservados; 28 entradas planificadas
- [x] AC-11.06 · Los comandos, el código y las respuestas publicados coinciden con los casos fijos
- [x] AC-11.07 · Carpetas examples, start y solution separadas y coherentes con las lecciones
- [x] AC-11.08 · Práctica solo en loopback, con datos ficticios y sin credenciales reales
- [x] AC-11.09 · Pruebas negativas del smoke, del parser y de la publicación
- [x] AC-11.10 · Checks obligatorios aprobados con logs reales
- [x] AC-11.11 · Codex Review en el HEAD exacto y auditoría separada
- [x] AC-11.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #13 (HEAD `b090876`) pasó los checks obligatorios (run 51171650231, intento 1), el Codex Review del HEAD exacto tras dos hallazgos corregidos y la auditoría separada. Se fusionó por squash con autorización explícita como `4622ec27d7a3b7c6e57fb91a7c0191c7e676cd86` (tree `9f5bb629ac4a56989851df11a01be3359a48976c`). El CI posterior al merge pasó (run 51172709693, intento 1).
