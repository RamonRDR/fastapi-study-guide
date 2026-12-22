# Sprint 06 · Errores y respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las siete lecciones del M04 (21 documentos Markdown), publicadas bajo el contrato de currículo 0.1.0, y la práctica en `inventory-service/steps/m04`: `examples` con el código mostrado en cada lección, `start` para quien estudia, `solution` de referencia y `requests` con los cuerpos de las solicitudes. Los datos de la práctica viven solo en memoria. Ninguna dependencia cambia. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las 67 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia, código y resultados esperados.

## Alcance de la evidencia

Los casos fijos están en `cases.json`. El comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado en `127.0.0.1`, con un puerto efímero, una vez para `urllib` y otra para curl, envía las solicitudes publicadas en orden y compara estado, media type, headers seleccionados y cuerpos exactos. Las pruebas exigen que los comandos, archivos y respuestas mostrados en los tres idiomas sean esos casos y archivos. El Markdown de las lecciones nunca se ejecuta.

Sin verificar: las respuestas de quien estudia a las actividades guiadas, salvo mediante la solución de referencia; Windows PowerShell más allá de la regla documentada de `curl.exe`; y la calidad del texto, que las comprobaciones de estructura no juzgan.

## Criterios de aceptación

- [x] AC-06.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-06.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-06.03 · Exactamente siete lecciones del M04, 21 archivos localizados
- [x] AC-06.04 · Estructura controlada de lección y navegación validadas
- [x] AC-06.05 · 106 IDs, rutas y dependencias preservados; 67 entradas planificadas
- [x] AC-06.06 · Los comandos, el código y las respuestas publicados coinciden con los casos fijos
- [x] AC-06.07 · Carpetas examples, start y solution separadas y coherentes con las lecciones
- [x] AC-06.08 · Práctica solo en loopback, con datos ficticios y sin credenciales reales
- [x] AC-06.09 · Pruebas negativas del smoke, del parser y de la publicación
- [x] AC-06.10 · Seis checks obligatorios aprobados con logs reales
- [x] AC-06.11 · Codex Review en el HEAD exacto y auditoría separada
- [x] AC-06.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #7 (HEAD `3bf4391`) pasó los checks obligatorios (run 51126346596, intento 3), el Codex Review del HEAD exacto tras un hallazgo corregido y la auditoría separada. Se fusionó por squash con autorización explícita como `c6a541d91ab4999412d45a6385cc341361860063` (tree `351af15cf5b6cfd2ccb63597495b89115124ae88`). El CI posterior al merge de ese commit pasó en Ubuntu y Windows (run 51139900512); el último job de macOS todavía esperaba un runner de GitHub cuando se registró esto. El commit siguiente de `main`, `f687ede`, pasó los cuatro checks obligatorios (run 51152745350, intento 1).
