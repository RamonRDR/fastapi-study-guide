# Sprint 15 · Preguntas de entrevista técnica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: la página de preguntas de entrevista técnica del M12 (tres documentos Markdown), publicada bajo el contrato de currículo 0.1.0: 24 preguntas, ocho por nivel, cada una con una respuesta de ejemplo, tres criterios, una pregunta de seguimiento y una lección. `interviews/questions/bank.json` es la única fuente. No hay ninguna dependencia nueva. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las tres entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten preguntas, criterios y orden.

## Alcance de la evidencia

El comando `python -m scripts.interview_pages` genera las páginas de nuevo en memoria y exige que los archivos publicados sean iguales. El banco debe tener el número aprobado de preguntas, todos los idiomas, tres criterios por pregunta y lecciones publicadas. Ningún programa evalúa las respuestas de los estudiantes.

Sin verificar: el contenido técnico de las respuestas de ejemplo, revisado por lectura y con las lecciones, pero no ejecutado; si dos personas darían los mismos puntos; y la relación entre los puntos y el resultado de una entrevista real.

## Criterios de aceptación

- [ ] AC-15.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [ ] AC-15.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-15.03 · Exactamente una página de preguntas, 3 archivos localizados
- [ ] AC-15.04 · 24 preguntas, 8 por nivel
- [ ] AC-15.05 · Respuesta de ejemplo, tres criterios y un seguimiento en cada pregunta
- [ ] AC-15.06 · 106 IDs, rutas y dependencias preservados; 3 entradas planificadas
- [ ] AC-15.07 · Preguntas separadas de las respuestas, para la práctica
- [ ] AC-15.08 · Autoevaluación humana, sin un programa o IA que dé nota
- [ ] AC-15.09 · Pruebas negativas del banco
- [ ] AC-15.10 · Checks obligatorios aprobados con logs reales
- [ ] AC-15.11 · Codex Review en el HEAD exacto y auditoría separada
- [ ] AC-15.12 · Squash autorizado y cierre posterior al merge
