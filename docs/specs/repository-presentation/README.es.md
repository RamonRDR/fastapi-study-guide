# Sprint 20 · README y presentación del repositorio

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: el README en tres idiomas en el estándar de las otras guías, una página con el [currículo completo](../../curriculum.es.md) y la comprobación `scripts/presentation.py` en el CI. No hay cambios en las lecciones, proyectos, referencia ni evaluaciones, ni ninguna dependencia nueva.

## Decisión

La primera parte de cada README es generada: el eslogan, el banner, los botones de idioma, los enlaces al Learning Hub y a las otras guías, los enlaces del autor, los badges técnicos y la tabla de los módulos. Los títulos, enlaces, conteos y versiones vienen del manifiesto, de los catálogos y del lock con hashes, así que no quedan desactualizados sin un error. El texto entre esas partes se escribe a mano.

El README anterior listaba las 106 entradas. La lista pasó a una página propia, también generada, y el README muestra una línea para cada módulo.

El HTML sigue prohibido en la guía. La única excepción es la parte generada exacta de los tres READMEs, y lo mismo vale para las direcciones externas de los badges.

## Alcance de la evidencia

Los números de pruebas en los badges son un snapshot de una ejecución en `main`, con enlace y fecha; no cambian solos. El badge de macOS no tiene número: ese sistema se ejecuta una vez por semana y antes de cada release ([ADR-0010](../../adr/0010-platform-compatibility.es.md)).

Sin verificar: las imágenes de shields.io y GitHub, que vienen de fuera del repositorio, y el aspecto del README en cada aplicación. Los topics y la imagen de vista previa son configuraciones de GitHub que solo el mantenedor puede guardar.

## Criterios de aceptación

- [x] AC-20.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-20.02 · README en tres idiomas con la misma estructura
- [x] AC-20.03 · Eslogan, banner, botones de idioma y enlaces al Learning Hub y a las guías
- [x] AC-20.04 · Badges técnicos con evidencia verificable y sin afirmaciones falsas
- [x] AC-20.05 · Tabla con los 13 módulos, primeras entradas y conteos del manifiesto
- [x] AC-20.06 · Página con las 106 entradas en tres idiomas
- [x] AC-20.07 · Cómo estudiar, requisitos y uso seguro explicados
- [x] AC-20.08 · Sin alegar afiliación, con autoría y licencia visibles
- [x] AC-20.09 · HTML y direcciones externas limitados a las partes generadas exactas
- [x] AC-20.10 · Pruebas de la comprobación para partes modificadas, ausentes y duplicadas
- [x] AC-20.11 · Checks obligatorios con logs reales, Codex Review en el HEAD exacto y auditoría separada
- [x] AC-20.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #22 (HEAD `24abc0e`) pasó los checks obligatorios (run 51205374804, intento 1), el Codex Review del HEAD exacto tras un hallazgo corregido y la auditoría separada. Se fusionó por squash con autorización explícita como `126aba1372d3c5904c00fcbb4de8add9a044858b` (tree `ae97e236e7ce845574576f71a4615c3f8789d04c`). El CI posterior al merge pasó (run 51206407283, intento 1).
