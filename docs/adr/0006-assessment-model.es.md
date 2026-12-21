# Modelo de evaluación y senioridad

[English](0006-assessment-model.md) · [Português](0006-assessment-model.pt-BR.md) · [Español](0006-assessment-model.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después de su squash autorizado. Las afirmaciones de implementación siguen limitadas a evidencias verificadas.

Perfil Standard: 36 quizzes (12/12/12), 12 desafíos (4/4/4), 24 preguntas técnicas (8/8/8), 8 proyectos (3/3/2) y 3 mocks (1/1/1; 30/45/60 minutos), en el orden Junior/Mid-level/Senior; la dificultad se registra aparte. Los quizzes se corrigen de forma determinista; los desafíos se comprueban con pruebas fijas con el `TestClient` de FastAPI, que comparan status, cabeceras seleccionadas y cuerpos JSON; las entrevistas y los mocks usan rúbricas y autoevaluación humana, nunca corrección por IA.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
