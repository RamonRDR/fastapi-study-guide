# Contrato de integración con el Learning Hub 1.0.0

[English](integration-contract.md) · [Português](integration-contract.pt-BR.md) · [Español](integration-contract.es.md)

Estado: integrado. El registry del Learning Hub lista esta guía con un lock en v1.0.0 (PR 21 de ese repositorio), y el README enlaza las otras guías y el [registro de guías relacionadas](related-guides.es.md). El sitio no cambia.

## 1. Lo que entrega la guía

Un commit de este repositorio público, identificado por su ID SHA-1 completo, de 40 caracteres, y por su tree. Los datos están en `curriculum/manifest.json` (IDs, orden, títulos, objetivos, prerrequisitos, seniority y las tres rutas localizadas de cada entrada), `reference/catalog.json` (100 entradas en 12 categorías), `quizzes/bank.json` (36 preguntas), `challenges/catalog.json` (12), `interviews/questions/bank.json` (24) e `interviews/mocks/catalog.json` (3). El archivo `tests/fixtures/inventory-service/contract-cases.json` tiene la versión y los casos fijos del Inventory Service. La ruta de cada página viene del manifiesto, y la navegación sigue su orden. Un consumidor usa el ID de la guía, el tipo y el ID estable como clave, y nunca forma un ID a partir de un título o de una ruta.

## 2. El lock de revisión

Un lock es un JSON estricto en UTF-8 que cumple `schemas/revision-lock.schema.json`: `lockVersion` 1.0.0, `guideId` fastapi-study-guide, `revision` y `tree` con IDs completos en minúsculas, `versions` con `manifest` 0.1.0 e `inventoryService` 0.1.0, y `blobs` con exactamente los IDs de blob de Git de los siete archivos anteriores y de `schemas/curriculum-manifest.schema.json`. Se rechazan las claves duplicadas, los campos que sobran o faltan, otras versiones y las revisiones cortas o simbólicas. Un lock es de confianza solo cuando el mantenedor aprobó su revisión exacta: un lock consistente de origen desconocido no es una autorización.

## 3. Cómo se acepta un snapshot

El consumidor se ejecuta desde herramientas de confianza, nunca desde el snapshot. Lee objetos de Git por ID completo en un repositorio local, con los objetos de reemplazo, las búsquedas tardías y los protocolos de red desactivados. La revisión debe ser un commit con la tree fijada. Cada entrada debe ser un archivo regular (modo 100644) en una ruta segura, sin colisiones de mayúsculas y minúsculas. Los límites son 1.024 archivos, 16 MiB en total, 2 MiB por archivo, 200 caracteres por ruta, 4.096 bytes por entrada del listado, y tiempo; Git se detiene en cuanto se supera un límite. Los archivos fijados deben ser iguales. Un lock con demasiado anidamiento, un repositorio sin todos los archivos de la tree, o un snapshot que no se puede escribir en la carpeta temporal, se rechaza de la misma forma.

Después, cada archivo se escribe en una carpeta privada nueva, tras comprobar su hash, y la carpeta debe tener exactamente los archivos de la tree. Las comprobaciones de confianza se ejecutan sobre estos bytes: el schema debe ser igual al de las herramientas, las versiones y el ID de la guía deben coincidir con el lock, la guía debe estar publicada por completo, y las comprobaciones de currículo, referencia, evaluación y entrevistas deben pasar, con las páginas generadas iguales a sus catálogos. La carpeta se elimina antes de que termine el comando, y el repositorio no cambia. Nada del snapshot se importa ni se ejecuta.

## 4. Entrega

Ejecuta desde una copia de confianza de esta guía:

```bash
python -m scripts.learning_hub_consumer --repository PATH --lock PATH
```

El código de salida 0 muestra una línea PASS con la revisión, los archivos, los bytes, las entradas y un resumen del inventario. El código de salida 1 muestra un motivo corto. El lock de referencia es solo para las pruebas y el CI. Un consumidor futuro conserva su último lock aceptado y cambia a uno nuevo solo después de que pase; la función `choose`, en el mismo módulo, muestra la regla. El commit y la tag de la release se registran después de su propia aprobación.

Fuera del alcance, cada uno con una aprobación separada: entradas y adaptadores en el registro, el sitio, el progreso de quien estudia, la verificación de firmas y cualquier descarga desde la red.
