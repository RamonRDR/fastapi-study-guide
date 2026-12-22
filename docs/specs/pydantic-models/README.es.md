# Sprint 04 · Modelos Pydantic y validación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las nueve lecciones del M02 (27 documentos Markdown), publicadas bajo el contrato de currículo 0.1.0, y la práctica en `inventory-service/steps/m02`: `examples` con el código mostrado en cada lección, `start` para quien estudia, `solution` de referencia y `requests` con los cuerpos de las solicitudes. Los datos de la práctica viven solo en memoria. Ninguna dependencia cambia. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las 81 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia, código y resultados esperados.

## Alcance de la evidencia

Los casos fijos están en `cases.json`. El comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado en `127.0.0.1`, con un puerto efímero, una vez para `urllib` y otra para curl, envía las solicitudes publicadas en orden y compara estado, media type, headers seleccionados y cuerpos exactos. Las pruebas exigen que los comandos, archivos y respuestas mostrados en los tres idiomas sean esos casos y archivos. El Markdown de las lecciones nunca se ejecuta.

Sin verificar: las respuestas de quien estudia a las actividades guiadas, salvo mediante la solución de referencia; Windows PowerShell más allá de la regla documentada de `curl.exe`; y la calidad del texto, que las comprobaciones de estructura no juzgan.

## Criterios de aceptación

- [x] AC-04.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-04.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-04.03 · Exactamente nueve lecciones del M02, 27 archivos localizados
- [x] AC-04.04 · Estructura controlada de lección y navegación validadas
- [x] AC-04.05 · 106 IDs, rutas y dependencias preservados; 81 entradas planificadas
- [x] AC-04.06 · Los comandos, el código y las respuestas publicados coinciden con los casos fijos
- [x] AC-04.07 · Carpetas examples, start y solution separadas y coherentes con las lecciones
- [x] AC-04.08 · Práctica solo en loopback, con datos ficticios y sin credenciales reales
- [x] AC-04.09 · Pruebas negativas del smoke, del parser y de la publicación
- [x] AC-04.10 · Seis checks obligatorios aprobados con logs reales
- [x] AC-04.11 · Codex Review en el HEAD exacto y auditoría separada
- [x] AC-04.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #5 (HEAD `1cdeda3`) pasó los seis checks obligatorios (run 51033852982, intento 2), el Codex Review del HEAD exacto tras dos hallazgos corregidos y la auditoría separada. Se fusionó por squash con autorización explícita como `18a43f3326133ef1ed57f60e984bb4df665f8b11` (tree `c40456bdcf24a9160f25dff038c396fc6c040270`). El CI posterior al merge pasó (run 51037981781, intento 4).
