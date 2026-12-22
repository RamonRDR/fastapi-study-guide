# Sprint 10 · Async, tareas en segundo plano y rendimiento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las siete lecciones del M08 (21 documentos Markdown), publicadas bajo el contrato de currículo 0.1.0, y la práctica en `inventory-service/steps/m08`: `examples` con el código mostrado en cada lección, `start` para quien estudia y `solution` de referencia. No hay ninguna dependencia nueva. `start/main.py` da respuestas correctas, pero espera en los lugares equivocados a propósito; `solution` lo corrige. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las 35 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia, código y resultados esperados.

## Alcance de la evidencia

Los casos fijos están en `cases.json`. El comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado en `127.0.0.1`, con un puerto efímero, una vez para `urllib` y otra para curl, envía las solicitudes publicadas en orden y compara estado, media type, headers seleccionados y cuerpos exactos. Las pruebas exigen que los comandos, archivos y respuestas mostrados en los tres idiomas sean esos casos y archivos. El Markdown de las lecciones nunca se ejecuta.

Sin verificar: las respuestas de quien estudia a las actividades guiadas, salvo mediante la solución de referencia; Windows PowerShell más allá de la regla documentada de `curl.exe`; y la calidad del texto, que las comprobaciones de estructura no juzgan. Los casos fijos comparan hechos que no dependen de la velocidad de la máquina, como el número de consultas; los números de latencia de `measure.py` y el comportamiento con varios workers no se comparan.

## Criterios de aceptación

- [x] AC-10.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-10.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-10.03 · Exactamente siete lecciones del M08, 21 archivos localizados
- [x] AC-10.04 · Estructura controlada de lección y navegación validadas
- [x] AC-10.05 · 106 IDs, rutas y dependencias preservados; 35 entradas planificadas
- [x] AC-10.06 · Los comandos, el código y las respuestas publicados coinciden con los casos fijos
- [x] AC-10.07 · Carpetas examples, start y solution separadas y coherentes con las lecciones
- [x] AC-10.08 · Práctica solo en loopback, con datos ficticios y sin credenciales reales
- [x] AC-10.09 · Pruebas negativas del smoke, del parser y de la publicación
- [x] AC-10.10 · Checks obligatorios aprobados con logs reales
- [x] AC-10.11 · Codex Review en el HEAD exacto y auditoría separada
- [x] AC-10.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #12 (HEAD `fb1f8f4`) pasó los checks obligatorios (run 51167827867, intento 1), el Codex Review del HEAD exacto sin hallazgos y la auditoría separada. Se fusionó por squash con autorización explícita como `87553146daee9847009f48c3dc5ea2843caec3d7` (tree `d19c4b4bd1f791db8b334a81a4797f9898c8f299`). El CI posterior al merge pasó (run 51170005187, intento 1).
