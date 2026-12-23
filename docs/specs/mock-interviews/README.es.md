# Sprint 16 · Entrevistas simuladas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las tres entrevistas simuladas del M12 (nueve documentos Markdown), publicadas bajo el contrato de currículo 0.1.0: Junior, 30 minutos; Mid-level, 45; y Senior, 60. Cada una tiene una presentación, preguntas técnicas del banco, una revisión de código, una tarea de diseño y las preguntas de la persona candidata, con cronograma y criterios. `interviews/mocks/catalog.json` es la única fuente. No hay ninguna dependencia nueva. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas y los prerrequisitos no cambian. No queda ninguna entrada planificada, así que el estado de la guía en el manifiesto ahora es `published`; esto trata del contenido y no es una release. El inglés es canónico; PT-BR y ES comparten partes, tiempos, criterios y código.

## Alcance de la evidencia

El comando `python -m scripts.interview_pages` exige que las páginas sean iguales al resultado de los catálogos, que el tiempo de las partes sea el tiempo del mock y que las preguntas sean de su nivel. El comando `python -m scripts.assessment_smoke` también ejecuta el código de las tres revisiones, con datos ficticios, y prueba los resultados incorrectos que mencionan los criterios. Ningún programa evalúa a las personas candidatas. Después de la 1.0.0, cada parte, excepto las preguntas técnicas, que el banco ya responde, también tiene una respuesta de ejemplo en la sección para quien entrevista. Una prueba exige estas respuestas en los tres idiomas y fuera de las tareas compartidas con la persona candidata; el verificador acepta un catálogo sin ellas, porque la release 1.0.0 no las tiene.

Sin verificar: el texto de las respuestas de ejemplo, que revisan personas y ningún programa ejecuta; los defectos que los criterios explican, pero el código no ejecuta, que son la sesión compartida, la consulta bloqueante, la falta de límite y la pérdida de una factura; si los tiempos son cómodos con personas reales; y la relación entre los puntos y una entrevista real.

## Criterios de aceptación

- [x] AC-16.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-16.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-16.03 · Exactamente tres mocks, 9 archivos localizados
- [x] AC-16.04 · 30, 45 y 60 minutos, iguales a la suma de las partes
- [x] AC-16.05 · Preguntas del banco con el nivel de cada mock
- [x] AC-16.06 · 106 IDs, rutas y dependencias preservados; ninguna entrada planificada
- [x] AC-16.07 · Criterios separados de las tareas compartidas con la persona candidata
- [x] AC-16.08 · Evaluación humana, sin un programa o IA que dé nota
- [x] AC-16.09 · Defectos del código revisado ejecutados y pruebas negativas
- [x] AC-16.10 · Checks obligatorios aprobados con logs reales
- [x] AC-16.11 · Codex Review en el HEAD exacto y auditoría separada
- [x] AC-16.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #18 (HEAD `000430e`) pasó los checks obligatorios (run 51185829544, intento 1), el Codex Review del HEAD exacto tras un hallazgo corregido y la auditoría separada. Se fusionó por squash con autorización explícita como `211588b9790a5e4eee51541c0ffa5005cad4b45a` (tree `cc479aaf7fbdf770ef6c75afc83da0d9bb1f7c26`). El CI posterior al merge pasó (run 51188356204, intento 1).
