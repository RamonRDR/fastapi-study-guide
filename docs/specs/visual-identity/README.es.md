# Sprint 19 · Identidad visual

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: la identidad visual V1 de la guía. Este sprint agrega 22 archivos originales (11 imágenes, cada una en SVG y PNG), 21 badges compartidos con las otras guías, la página de los [archivos](../../assets/learning-hub/README.es.md), el [origen y el SHA-256](asset-provenance.json) de cada archivo y la comprobación `scripts/validate_assets.py` en el CI. El README todavía no cambia: eso es el Sprint 20. No hay cambios en el currículo ni ninguna dependencia nueva.

## Decisión

El mantenedor recibió cuatro opciones en una hoja, sobre fondo oscuro y claro y en tamaños pequeños, y eligió el rayo en rosa, `#EC4899`. El hexágono, las llaves, el símbolo de código, el libro, los tamaños y el diseño son los de las otras guías; solo cambian el símbolo del centro y el color. El logo oficial de FastAPI también tiene un rayo; este tiene otra forma y otro color, y nada sugiere el apoyo de sus autores.

El rosa tiene un contraste de 5,37:1 con el fondo azul marino y de 3,37:1 con el claro, así que se usa en formas, no en texto pequeño. En 24 píxeles, el libro y el símbolo de código pierden detalle. Las imágenes tienen el texto como formas, así que no necesitan una fuente.

## Alcance de la evidencia

La comprobación lee cada archivo con la biblioteca estándar: lista exacta de archivos, SHA-256, tamaño de cada imagen y una lista cerrada de elementos y atributos de SVG, sin scripts, direcciones externas ni texto vivo (seis badges compartidos más antiguos conservan su texto original). La tarjeta muestra 13 módulos, 106 entradas, 8 proyectos y 36 quizzes, y estos números se comparan con el currículo. Los badges compartidos son iguales, byte a byte, a los del Learning Hub en el commit indicado en el archivo de origen. Los archivos PNG se exportaron de los SVG con Chromium.

Sin verificar: cómo muestra cada sitio la imagen de vista previa, que el mantenedor debe subir en la configuración de GitHub, y la opinión de lectores sobre el arte.

## Criterios de aceptación

- [x] AC-19.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-19.02 · Arte elegido por el mantenedor antes de la implementación
- [x] AC-19.03 · Misma geometría y diseño de las otras guías
- [x] AC-19.04 · 22 archivos originales, en SVG y PNG, con los tamaños aprobados
- [x] AC-19.05 · 21 badges compartidos iguales a su origen
- [x] AC-19.06 · Origen y SHA-256 de cada archivo registrados
- [x] AC-19.07 · Archivos SVG sin scripts, direcciones externas ni texto vivo
- [x] AC-19.08 · Números de la tarjeta comparados con el currículo
- [x] AC-19.09 · Página de los archivos en tres idiomas, con autoría y licencias
- [x] AC-19.10 · Pruebas de la comprobación para archivos modificados, ausentes y de más
- [x] AC-19.11 · Checks obligatorios con logs reales, Codex Review en el HEAD exacto y auditoría separada
- [x] AC-19.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #21 (HEAD `595a3f8`) pasó los checks obligatorios (run 51202849098, intento 1), el Codex Review del HEAD exacto sin hallazgos y la auditoría separada. Se fusionó por squash con autorización explícita como `38cf8587abc72f60ce8a8ea9f659585c80dfc0fd` (tree `88e1dc3240a2ca7f5bccea3cb009c3c5c3ccdb8f`). El CI posterior al merge pasó (run 51204284530, intento 1).
