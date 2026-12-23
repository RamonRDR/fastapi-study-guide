# Sprint 17 · Fundación del Learning Hub

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: el lado de la guía en la integración con el Learning Hub, y nada más. Este sprint agrega `schemas/revision-lock.schema.json` (lock 1.0.0), un lock de referencia en `tests/fixtures/learning-hub/reference-lock.json`, el consumidor de solo lectura `scripts/learning_hub_consumer.py` con sus pruebas, un paso de CI y el [contrato de integración](integration-contract.es.md). El diseño es el mismo de la HTTP & API Study Guide, que el Learning Hub ya usa. No hay ninguna dependencia nueva ni cambios en el currículo. El registro del Learning Hub, las otras guías y el sitio no cambian, y no se publica ninguna release: la integración después de la release necesita una aprobación separada.

## Contenido fijado

El lock de referencia apunta a la release v1.0.0: commit `d1bb4a77bfd2480849cd7ad2f5ff95f77429238a`, tree `1a26171c122a07c8f183e271a92fae760ebb08aa`, 830 archivos regulares y 3.919.653 bytes, con 13 módulos y 106 entradas publicadas. Hasta la release, apuntaba a `main` después del Sprint 16 (`211588b`); los ocho IDs de blob son los mismos en los dos commits. Fija los IDs de blob de Git de ocho archivos de datos, el manifiesto 0.1.0 y el contrato 0.1.0 del Inventory Service. Es un dato para las pruebas y el CI, no un lock activo de un sitio, y no apunta al commit que lo agrega.

## Alcance de la evidencia

Las pruebas crean repositorios desechables con comandos de Git y prueban cada rechazo: formato y versiones del lock, revisiones ausentes y mezcladas, symlinks, submódulos y archivos ejecutables, nombres inseguros y colisiones, archivos fijados modificados y ausentes, bytes corruptos, y límites de archivos, bytes, tamaño, longitud de la ruta y tiempo, un lock con demasiado anidamiento y un fallo de la carpeta temporal. Con la guía real fijada, cambian un archivo por vez (una lección, una página de referencia, una página de quiz, una página de mock, un banco de preguntas, el estado de la guía y una entrada todavía planificada) y exigen un rechazo. También comprueban que el repositorio no cambia, que no queda ninguna carpeta temporal, y un rollback local: un candidato roto mantiene el lock actual, un candidato válido se elige solo después de pasar, y la vuelta da el mismo inventario. El CI descarga el historial completo y falla si el commit fijado no está.

Se probaron 22 mutaciones, cada una desactiva una comprobación: una prueba detecta 20 de ellas. Las otras dos son segundas barreras: otra comprobación detiene el mismo caso antes o justo después. Sin verificar: la firma de los commits, porque un ID de Git no es una firma; programas hostiles que cambien la carpeta temporal al mismo tiempo; la calidad de los textos, que revisan personas; y la integración real en el Learning Hub.

## Criterios de aceptación

- [x] AC-17.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-17.02 · Especificación trilingüe y contrato de integración 1.0.0
- [x] AC-17.03 · Schema del lock 1.0.0 con formato estricto, versiones exactas y ocho archivos fijados
- [x] AC-17.04 · Lock de referencia con el commit aprobado después del Sprint 16, no activo y sin apuntar a sí mismo
- [x] AC-17.05 · Solo herramientas de confianza; el contenido del snapshot nunca se descarga como copia de trabajo, se importa ni se ejecuta
- [x] AC-17.06 · Objetos de Git por ID completo, sin objetos de reemplazo, búsqueda tardía ni red
- [x] AC-17.07 · Solo archivos regulares en rutas seguras, con límites de archivos, bytes, tamaño y tiempo
- [x] AC-17.08 · Carpeta temporal privada y desechable, inventario exacto y repositorio sin cambios
- [x] AC-17.09 · Comprobaciones de currículo, referencia, evaluación y entrevistas en los bytes copiados
- [x] AC-17.10 · Caso real positivo, casos negativos y rollback local
- [x] AC-17.11 · Checks obligatorios con logs reales, Codex Review en el HEAD exacto y auditoría separada
- [x] AC-17.12 · Squash autorizado y cierre posterior al merge, sin cambios en el registro, en otra guía, en el sitio ni en una release

## Cierre

El PR #19 (HEAD `4ca4ff8`) pasó los checks obligatorios (run 51195323514, intento 1), el Codex Review del HEAD exacto tras tres hallazgos resueltos y la auditoría separada. Se fusionó por squash con autorización explícita como `7799a14ce2938ba2375b1a54e23d80ab825072f5` (tree `10b036190dae7a4f810b1aa0652808c5114972df`). El CI posterior al merge pasó (run 51197246081, intento 1).
