# Sprint 07 · Persistencia, ORM y migraciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las nueve lecciones del M05 (27 documentos Markdown), publicadas bajo el contrato de currículo 0.1.0, y la práctica en `inventory-service/steps/m05`: `examples` con el código mostrado en cada lección, `start` para quien estudia, `solution` de referencia y `requests` con los cuerpos de las solicitudes. Los datos de la práctica viven en archivos SQLite locales que Git ignora; el smoke usa archivos temporales. SQLAlchemy y Alembic son las únicas dependencias directas nuevas. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las 58 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia, código y resultados esperados.

## Alcance de la evidencia

Los casos fijos están en `cases.json`. El comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado en `127.0.0.1`, con un puerto efímero, una vez para `urllib` y otra para curl, envía las solicitudes publicadas en orden y compara estado, media type, headers seleccionados y cuerpos exactos. Las pruebas exigen que los comandos, archivos y respuestas mostrados en los tres idiomas sean esos casos y archivos. El Markdown de las lecciones nunca se ejecuta.

Sin verificar: las respuestas de quien estudia a las actividades guiadas, salvo mediante la solución de referencia; Windows PowerShell más allá de la regla documentada de `curl.exe`; y la calidad del texto, que las comprobaciones de estructura no juzgan. Los comandos de migración que escriben archivos en la carpeta start se comprobaron a mano solo en Linux.

## Criterios de aceptación

- [x] AC-07.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-07.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-07.03 · Exactamente nueve lecciones del M05, 27 archivos localizados
- [x] AC-07.04 · Estructura controlada de lección y navegación validadas
- [x] AC-07.05 · 106 IDs, rutas y dependencias preservados; 58 entradas planificadas
- [x] AC-07.06 · Los comandos, el código y las respuestas publicados coinciden con los casos fijos
- [x] AC-07.07 · Carpetas examples, start y solution separadas y coherentes con las lecciones
- [x] AC-07.08 · Práctica solo en loopback, con datos ficticios y sin credenciales reales
- [x] AC-07.09 · Pruebas negativas del smoke, del parser y de la publicación
- [x] AC-07.10 · Checks obligatorios aprobados con logs reales
- [x] AC-07.11 · Codex Review en el HEAD exacto y auditoría separada
- [x] AC-07.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #8 (HEAD `9c985fb`) pasó los checks obligatorios (run 51153298448, intento 1), el Codex Review del HEAD exacto tras un hallazgo corregido y la auditoría separada. Se fusionó por squash con autorización explícita como `97a3e76dd6b559ff79dc476c3ca8c9404e015558` (tree `3d4ca5501de4923d51b854eabcd67a9da99c1051`). El CI posterior al merge pasó (run 51155950368, intento 1).
