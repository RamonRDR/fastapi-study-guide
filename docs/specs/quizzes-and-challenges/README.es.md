# Sprint 14 · Quizzes y desafíos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: los tres quizzes y los desafíos del M12 (12 documentos Markdown), publicados bajo el contrato de currículo 0.1.0: 36 preguntas, 12 por nivel, y 12 desafíos, cuatro por nivel, con `start.py` y `solution.py`. `quizzes/bank.json` y `challenges/catalog.json` son las únicas fuentes. No hay ninguna dependencia nueva. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las cuatro entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten preguntas, opciones, respuestas, código y casos.

## Alcance de la evidencia

El comando `python -m scripts.quiz` compara letras con la clave de respuestas; ninguna parte de la corrección usa IA. El comando `python -m scripts.assessment_smoke` ejecuta la evidencia de 31 respuestas con las versiones bloqueadas y los 38 escenarios de los desafíos: todos deben fallar con `start.py` y pasar con `solution.py`. Las páginas deben ser iguales al resultado de los catálogos.

Sin verificar: la evidencia de cinco respuestas, sobre el orden sin ORDER BY, el header `Sunset`, la pérdida de una tarea en segundo plano, el cambio de nombre de una columna y un secreto filtrado, que se explican, pero no se ejecutan; el código de los estudiantes, que se ejecuta en su computadora sin aislamiento; el orden de las listas en dos desafíos, porque el conjunto de datos ya está en ese orden; y el efecto de varios workers.

## Criterios de aceptación

- [x] AC-14.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-14.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-14.03 · Exactamente tres quizzes y una página de desafíos, 12 archivos localizados
- [x] AC-14.04 · 36 preguntas, 12 por nivel, con una respuesta correcta
- [x] AC-14.05 · 12 desafíos, cuatro por nivel, con inicio y solución
- [x] AC-14.06 · 106 IDs, rutas y dependencias preservados; 4 entradas planificadas
- [x] AC-14.07 · Corrección determinista, sin IA
- [x] AC-14.08 · Todos los escenarios fallan con start.py y pasan con solution.py
- [x] AC-14.09 · Pruebas negativas de los catálogos, de la corrección y del verificador
- [x] AC-14.10 · Checks obligatorios aprobados con logs reales
- [x] AC-14.11 · Codex Review en el HEAD exacto y auditoría separada
- [x] AC-14.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #16 (HEAD `9119432`) pasó los checks obligatorios (run 51181931794, intento 1), el Codex Review del HEAD exacto tras dos hallazgos resueltos y la auditoría separada. Se fusionó por squash con autorización explícita como `6d7386b6abe35d279d03a19cd0eb136d3f710a20` (tree `e7da5a81959c133ca2111467a83f4f5860871c24`). El CI posterior al merge pasó (run 51182862291, intento 1).
