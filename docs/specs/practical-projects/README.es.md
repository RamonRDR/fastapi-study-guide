# Sprint 12 · Proyectos prácticos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: los ocho proyectos prácticos del M10 (24 documentos Markdown), publicados bajo el contrato de currículo 0.1.0: tres de nivel Junior, tres Semi-senior y dos Senior. Cada carpeta de `projects/` tiene `start` para quien estudia, `solution` como una respuesta posible y las mismas pruebas fijas en las dos. Cada proyecto trae un escenario, instrucciones, resultados esperados, validación y una rúbrica de 100 puntos para la autoevaluación. No hay ninguna dependencia nueva. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las 20 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia, comandos y resultados esperados.

## Alcance de la evidencia

El comando `python -m scripts.project_smoke` ejecuta los comandos de prueba publicados y compara el resumen de pytest con `projects/cases.json`: en `start` las pruebas fijas deben fallar, y en `solution` todas deben pasar. Las pruebas exigen los mismos comandos y resultados en los tres idiomas, los mismos archivos fijos en las dos carpetas y rúbricas que suman 100. En el proyecto sobre pruebas, las pruebas fijas ponen nueve errores en una copia temporal de la aplicación, uno cada vez, y exigen que las pruebas de quien estudia noten cada uno. El Markdown de los proyectos nunca se ejecuta.

Sin verificar: los proyectos de quien estudia; el plan escrito del contrato versionado y la revisión escrita del último proyecto, evaluados con la rúbrica; cualquier despliegue real; y la calidad del texto, que las comprobaciones de estructura no juzgan.

## Criterios de aceptación

- [x] AC-12.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-12.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-12.03 · Exactamente ocho proyectos del M10, 24 archivos localizados, en los niveles aprobados
- [x] AC-12.04 · Estructura controlada de proyecto y navegación validadas
- [x] AC-12.05 · 106 IDs, rutas y dependencias preservados; 20 entradas planificadas
- [x] AC-12.06 · Los comandos y resultados publicados coinciden con los casos fijos
- [x] AC-12.07 · Las pruebas fijas fallan en start y pasan en solution, con archivos fijos idénticos
- [x] AC-12.08 · Datos ficticios, sin credenciales reales y sin despliegue real
- [x] AC-12.09 · Pruebas negativas de la estructura de proyecto y del smoke
- [x] AC-12.10 · Checks obligatorios aprobados con logs reales
- [x] AC-12.11 · Codex Review en el HEAD exacto y auditoría separada
- [x] AC-12.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #14 (HEAD `e219d71`) pasó los checks obligatorios (run 51173952834, intento 1), el Codex Review del HEAD exacto tras cuatro hallazgos resueltos y la auditoría separada. Se fusionó por squash con autorización explícita como `6644b473911f2d9633c80c62d2aca5d8db75f4c0` (tree `b392632c907a476cc774e11eedb3e421a080d33f`). El CI posterior al merge pasó (run 51175644332, intento 1).
