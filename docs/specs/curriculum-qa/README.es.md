# Sprint 18 · QA final del currículo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: una última revisión de calidad de la guía publicada, antes de la identidad visual, la presentación y la release. Este sprint agrega `scripts/curriculum_qa.py`, una comprobación de solo lectura que mantiene los tres idiomas alineados y las direcciones dentro de una política, la ejecuta en el CI, registra la revisión y corrige lo que encontró. Cambia cuatro frases de las lecciones. No cambia ninguna entrada, ID, ruta, ejemplo, caso fijo, dependencia ni lock.

## Método

La comprobación mecánica lee todos los archivos Markdown versionados: 454 documentos en 151 grupos de tres idiomas, con las 106 entradas del currículo, y la plantilla de pull request en inglés. En cada grupo, el número de líneas, los niveles de los títulos y los bloques de código deben ser iguales. Un bloque marcado como `text` puede traducirse; cualquier otro debe ser idéntico, byte a byte. En las páginas del currículo, el código dentro del texto también debe ser igual. Los archivos deben quedar en un subconjunto de Markdown que la comprobación puede comparar, sin HTML. Las 990 direcciones deben ser locales, un nombre reservado para ejemplos, un archivo SQLite de práctica, la documentación de JSON Schema o la dirección para clonar este repositorio. Las marcas de texto sin terminar se rechazan. Las otras comprobaciones del CI siguen sin cambios: ejecutan las lecciones, los proyectos, las entradas de referencia, las respuestas y los códigos revisados.

La revisión humana empezó por las partes que hacen afirmaciones técnicas. Los conceptos, los errores comunes y las notas de seguridad de las 78 lecciones se leyeron en los tres idiomas. Los escenarios, las instrucciones y las rúbricas de los 8 proyectos, las 100 entradas de referencia, las 36 preguntas de quiz, los 12 desafíos, las 24 respuestas de entrevista y las 3 entrevistas simuladas se leyeron en inglés. Las afirmaciones dudosas se probaron con las versiones del lock.

## Hallazgos

| ID | Severidad | Dónde | Observado | Corrección |
| --- | --- | --- | --- | --- |
| QA18-001 | Mayor | M06, CORS, errores comunes | El texto decía que `*` no funciona junto con credenciales. En la versión instalada, el middleware pasa a aceptar el origen de quien lo pide, así que cualquier página podría leer respuestas privadas | Se explica el peligro, con el nombre de la opción |
| QA18-002 | Menor | M02, conceptos básicos de Pydantic, errores comunes | El texto decía que un atributo sin anotación de tipo no se convierte en campo. Pydantic se niega a crear la clase | Reescrito con un ejemplo |
| QA18-003 | Menor | M00, entorno de Python, conceptos | El texto nombraba solo FastAPI y Uvicorn como paquetes directos, pero el archivo tiene diez desde sprints posteriores | Se mencionan las otras bibliotecas |
| QA18-004 | Menor | M02, tipos de campo, español | Una lección usaba para los centavos una palabra distinta de la del resto de la guía | La misma palabra en todas partes |

La primera ejecución de la comprobación dio 63 avisos, y ninguno era un error de la guía: venían de reglas copiadas de otra guía, como el rechazo de direcciones SQLite y del SKU ficticio XXX-999. Las reglas se adaptaron, con pruebas para lo que todavía debe rechazarse. La comparación de los idiomas no encontró ninguna diferencia.

## Evidencia y limitaciones

Se probaron 23 mutaciones, cada una desactiva una regla, y una prueba detecta todas. El workflow también se ejecuta manualmente en Ubuntu, Windows y macOS en este sprint, porque las lecciones a partir del Sprint 07 todavía no tenían resultado en macOS; el resultado queda registrado en el pull request. El commit exacto de la release necesita su propia ejecución en los tres sistemas.

Sin verificar: cada frase fuera de las secciones anteriores, si la documentación externa está en línea, y la calidad de la traducción por una persona revisora nativa de español.

## Criterios de aceptación

- [x] AC-18.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-18.02 · Especificación trilingüe con método, hallazgos y limitaciones
- [x] AC-18.03 · Comprobación de solo lectura de todo archivo Markdown versionado, en el CI
- [x] AC-18.04 · Los tres idiomas tienen las mismas líneas, títulos, bloques de código y código en el texto del currículo
- [x] AC-18.05 · Direcciones dentro de la política y ningún texto sin terminar
- [x] AC-18.06 · Revisión humana registrada con su cobertura
- [x] AC-18.07 · Cada hallazgo corregido en los idiomas que afecta
- [x] AC-18.08 · IDs, rutas, ejemplos, casos fijos, dependencias y lock de referencia sin cambios
- [x] AC-18.09 · Pruebas de la comprobación, con mutaciones
- [x] AC-18.10 · Ejecución manual en Ubuntu, Windows y macOS, con el resultado en el pull request
- [x] AC-18.11 · Checks obligatorios con logs reales, Codex Review en el HEAD exacto y auditoría separada
- [x] AC-18.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #20 (HEAD `6cd13ef`) pasó los checks obligatorios (run 51198208980, intento 1), el Codex Review del HEAD exacto sin hallazgos y la auditoría separada. Se fusionó por squash con autorización explícita como `022fcc185a918085db25e60609cf142e2479f980` (tree `8caa1d6f304ba3fa5241c3a910efc24ecf690e0f`). El CI posterior al merge pasó (run 51201905181, intento 1).
