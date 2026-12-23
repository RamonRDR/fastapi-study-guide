# Sprint 21 · Release final v1.0.0

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las [notas de la release](../../releases/v1.0.0.es.md) en tres idiomas, el changelog de la versión 1.0.0, la versión en el README y la política de seguridad actualizada. No hay cambios en las lecciones, proyectos, referencia, evaluaciones, Inventory Service ni lock de dependencias.

## Orden de la publicación

1. El pull request pasa los checks obligatorios, Codex Review y una auditoría separada, y el mantenedor autoriza el squash.
2. Una ejecución manual del commit exacto de `main` pasa en Ubuntu, Windows y macOS ([ADR-0010](../../adr/0010-platform-compatibility.es.md)).
3. El mantenedor guarda los topics y la imagen de vista previa en la configuración de GitHub.
4. Con otra autorización, se crea la tag anotada `v1.0.0` en ese commit y, después, la GitHub Release. La tag no se mueve después.
5. Un último pull request apunta el lock de referencia a la release y registra el cierre.

Hasta el cuarto paso, la versión 1.0.0 es una candidata. La integración con el Learning Hub no forma parte de este sprint y necesita su propia autorización.

## Criterios de aceptación

- [ ] AC-21.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [ ] AC-21.02 · Notas de la release en tres idiomas con la misma estructura
- [ ] AC-21.03 · Números de las notas comparados con el manifiesto y los catálogos por una prueba
- [ ] AC-21.04 · Limitaciones conocidas declaradas en las notas
- [ ] AC-21.05 · Changelog con la versión 1.0.0 y el historial de desarrollo
- [ ] AC-21.06 · Ningún cambio en el currículo, la práctica o las dependencias
- [ ] AC-21.07 · Checks obligatorios con logs reales, Codex Review en el HEAD exacto y auditoría separada
- [ ] AC-21.08 · Squash autorizado y `main` verificada
- [ ] AC-21.09 · Ejecución manual del commit exacto en Ubuntu, Windows y macOS
- [ ] AC-21.10 · Topics e imagen de vista previa guardados por el mantenedor
- [ ] AC-21.11 · Tag anotada y GitHub Release autorizadas en el commit verificado
- [ ] AC-21.12 · Lock de referencia en la release y cierre registrado
