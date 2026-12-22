# Sprint 15 · Preguntas de entrevista técnica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: la página de preguntas de entrevista técnica del M12 (tres documentos Markdown), publicada bajo el contrato de currículo 0.1.0: 24 preguntas, ocho por nivel, cada una con una respuesta de ejemplo, tres criterios, una pregunta de seguimiento y una lección. `interviews/questions/bank.json` es la única fuente. No hay ninguna dependencia nueva. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las tres entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten preguntas, criterios y orden.

## Alcance de la evidencia

El comando `python -m scripts.interview_pages` genera las páginas de nuevo en memoria y exige que los archivos publicados sean iguales. El banco debe tener el número aprobado de preguntas, todos los idiomas, tres criterios por pregunta y lecciones publicadas. Ningún programa evalúa las respuestas de los estudiantes.

Sin verificar: el contenido técnico de las respuestas de ejemplo, revisado por lectura y con las lecciones, pero no ejecutado; si dos personas darían los mismos puntos; y la relación entre los puntos y el resultado de una entrevista real.

## Criterios de aceptación

- [x] AC-15.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-15.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-15.03 · Exactamente una página de preguntas, 3 archivos localizados
- [x] AC-15.04 · 24 preguntas, 8 por nivel
- [x] AC-15.05 · Respuesta de ejemplo, tres criterios y un seguimiento en cada pregunta
- [x] AC-15.06 · 106 IDs, rutas y dependencias preservados; 3 entradas planificadas
- [x] AC-15.07 · Preguntas separadas de las respuestas, para la práctica
- [x] AC-15.08 · Autoevaluación humana, sin un programa o IA que dé nota
- [x] AC-15.09 · Pruebas negativas del banco
- [x] AC-15.10 · Checks obligatorios aprobados con logs reales
- [x] AC-15.11 · Codex Review en el HEAD exacto y auditoría separada
- [x] AC-15.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #17 (HEAD `7a45d7d`) pasó los checks obligatorios (run 51183907490, intento 1), el Codex Review del HEAD exacto sin hallazgos y la auditoría separada. Se fusionó por squash con autorización explícita como `d2702b1f68322549b74f11a9424d613d91553c8a` (tree `3d1e23badb567abfff2bacf93183910da25873eb`). El CI posterior al merge pasó (run 51184920671, intento 1).
