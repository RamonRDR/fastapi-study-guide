# Sprint 03 · Path operations y enrutamiento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las ocho lecciones del M01 (24 documentos Markdown), publicadas bajo el contrato de currículo 0.1.0, y la práctica en `inventory-service/steps/m01`: `examples` con el código mostrado en cada lección, `start` para quien estudia, `solution` de referencia y `requests` con los cuerpos de las solicitudes. Los datos de la práctica viven solo en memoria. Ninguna dependencia cambia. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las 90 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia, código y resultados esperados.

## Alcance de la evidencia

Los casos fijos están en `cases.json`. El comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado en `127.0.0.1`, con un puerto efímero, una vez para `urllib` y otra para curl, envía las solicitudes publicadas en orden y compara estado, media type, headers seleccionados y cuerpos exactos. Las pruebas exigen que los comandos, archivos y respuestas mostrados en los tres idiomas sean esos casos y archivos. El Markdown de las lecciones nunca se ejecuta.

Sin verificar: las respuestas de quien estudia a las actividades guiadas, salvo mediante la solución de referencia; Windows PowerShell más allá de la regla documentada de `curl.exe`; y la calidad del texto, que las comprobaciones de estructura no juzgan.

## Criterios de aceptación

- [x] AC-03.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-03.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-03.03 · Exactamente ocho lecciones del M01, 24 archivos localizados
- [x] AC-03.04 · Estructura controlada de lección y navegación validadas
- [x] AC-03.05 · 106 IDs, rutas y dependencias preservados; 90 entradas planificadas
- [x] AC-03.06 · Los comandos, el código y las respuestas publicados coinciden con los casos fijos
- [x] AC-03.07 · Carpetas examples, start y solution separadas y coherentes con las lecciones
- [x] AC-03.08 · Práctica solo en loopback, con datos ficticios y sin credenciales reales
- [x] AC-03.09 · Pruebas negativas del smoke, del parser y de la publicación
- [x] AC-03.10 · Seis checks obligatorios aprobados con logs reales
- [x] AC-03.11 · Codex Review en el HEAD exacto y auditoría separada
- [x] AC-03.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #4 (HEAD `83be6ad`) pasó los seis checks obligatorios (run 50951944661, intento 1), el Codex Review del HEAD exacto tras un hallazgo corregido y la auditoría separada. Se fusionó por squash con autorización explícita como `b95bb35208c47dacf42fef5b180b7b67c253259b` (tree `1da4ebca39da2b8b6ef4aa7d22314be3804f0d20`). El CI posterior al merge pasó (run 51031775166, intento 1).
