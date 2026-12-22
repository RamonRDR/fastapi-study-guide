# Sprint 13 · Referencia de FastAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las 12 categorías de la referencia de FastAPI del M11 (36 documentos Markdown), publicadas bajo el contrato de currículo 0.1.0, con las 100 entradas planificadas. `reference/catalog.json` es la única fuente: cada entrada tiene una finalidad, una firma con las opciones más útiles, un ejemplo y una lección. Cuando ninguna lección enseña el elemento, la página dice que aparece solo en la referencia y enlaza la lección más cercana. No hay ninguna dependencia nueva. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las 8 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten entradas, secuencia, firmas y código.

## Alcance de la evidencia

El comando `python -m scripts.reference_pages` genera las páginas de nuevo en memoria y exige que los archivos publicados sean iguales. El comando `python -m scripts.reference_smoke` ejecuta cada ejemplo en Python con las versiones bloqueadas, comprueba que el objeto y las opciones documentados existen y lee cada comando de uvicorn con el parser del propio uvicorn, sin iniciar un servidor.

Sin verificar: las opciones de `pytest.raises` y `create_engine`, que aceptan cualquier nombre y se confirman solo con los ejemplos; el efecto de las opciones de uvicorn en un servidor en ejecución; las opciones que las firmas dejan fuera; y la calidad del texto, que las comprobaciones de estructura no juzgan.

## Criterios de aceptación

- [ ] AC-13.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [ ] AC-13.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-13.03 · Exactamente 12 categorías del M11, 36 archivos localizados
- [ ] AC-13.04 · 100 entradas, con el número aprobado en cada categoría
- [ ] AC-13.05 · Páginas idénticas al resultado del catálogo
- [ ] AC-13.06 · 106 IDs, rutas y dependencias preservados; 8 entradas planificadas
- [ ] AC-13.07 · Todo ejemplo en Python ejecutado y todo comando de uvicorn leído
- [ ] AC-13.08 · Los objetos y las opciones documentados existen en las versiones bloqueadas
- [ ] AC-13.09 · Pruebas negativas del catálogo y del smoke
- [ ] AC-13.10 · Checks obligatorios aprobados con logs reales
- [ ] AC-13.11 · Codex Review en el HEAD exacto y auditoría separada
- [ ] AC-13.12 · Squash autorizado y cierre posterior al merge
