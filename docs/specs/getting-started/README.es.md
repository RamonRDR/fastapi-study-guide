# Sprint 02 · Primeros pasos y entorno

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las ocho lecciones del M00 (24 documentos Markdown), publicadas bajo el contrato de currículo 0.1.0, y la práctica del M00 en `inventory-service/steps/m00`, con una carpeta `start` para quien estudia y una carpeta `solution` de referencia. El Inventory Service 0.1.0, su conjunto de datos, el lock de dependencias, los IDs de las entradas, los prerrequisitos y las 98 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia, código y resultados esperados. El estado de la guía es in-progress mientras solo algunas entradas estén publicadas.

## Alcance de la evidencia

El smoke del M00 inicia cada comando de servidor publicado en `127.0.0.1`, con un puerto efímero, y envía las solicitudes publicadas con `urllib` y curl. Compara estado, media type y cuerpos exactos, excepto en las páginas de documentación y en el documento OpenAPI, donde compara solo estado y media type. También ejecuta el cliente de Python publicado y comprueba la línea de log y el error del ejemplo de depuración. Las pruebas exigen que los comandos, el código y los resultados mostrados en los tres idiomas coincidan con esos casos y archivos. El Markdown de las lecciones nunca se ejecuta.

Sin verificar en el CI: los instaladores, los scripts de activación, las páginas del navegador que dependen de archivos externos y la recarga automática, comprobada a mano solo en Linux. Las comprobaciones de estructura no juzgan la calidad del texto.

## Criterios de aceptación

- [x] AC-02.01 · Cierre del Sprint 01 registrado y gobernanza sin cambios
- [x] AC-02.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-02.03 · Exactamente ocho lecciones del M00, 24 archivos localizados
- [x] AC-02.04 · Estructura controlada de lección y navegación validadas
- [x] AC-02.05 · 106 IDs, rutas y dependencias preservados; 98 entradas planificadas
- [x] AC-02.06 · Los comandos, el código y los resultados publicados coinciden con las comprobaciones fijas
- [x] AC-02.07 · Carpetas start y solution separadas y coherentes con las lecciones
- [x] AC-02.08 · Práctica solo en loopback, con datos ficticios y sin credenciales
- [x] AC-02.09 · Pruebas negativas de publicación y de estructura de lección
- [x] AC-02.10 · Seis checks obligatorios aprobados con logs reales
- [x] AC-02.11 · Codex Review en el HEAD exacto y auditoría separada
- [x] AC-02.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #3 (HEAD `7a4de02`) pasó los seis checks obligatorios (run 50930217802, intento 2), el Codex Review del HEAD exacto tras un hallazgo corregido y la auditoría separada. Se fusionó por squash con autorización explícita como `421aa35b3986dfbc97126838c5ff5e3b5a300c0a` (tree `76409d3d6c17c2338b12cd8af204d36b315e79fe`). El CI posterior al merge pasó (run 50934781616, intento 2). En las dos runs, el primer intento terminó porque GitHub no tenía un runner macOS disponible.
