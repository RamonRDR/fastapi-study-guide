# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Estado actual: Sprint 01 cerrado; solo el AC-01.03 sigue abierto hasta la release.

Línea base verificada el 2026-12-21 mediante la API de GitHub: repositorio público, licencia MIT, rama predeterminada `main`. El commit raíz `dc78d8d` lo creó GitHub junto con el repositorio (solo el README, firma válida), con autoría noreply. A pedido del mantenedor, el 2026-12-21, los archivos de creación que faltaban en el commit raíz (el `LICENSE` MIT y la plantilla `.gitignore` de Python de GitHub) se enviaron directamente a `main` como `c0a1807`, antes de que existiera cualquier ruleset, con autoría noreply y sin firma. La descripción, el sitio y los seis topics iniciales (fastapi, learning-hub, multilingual, open-source, python, study-guide) los definió el mantenedor y se releyeron. Configuración: solo squash merge, borrado automático de ramas activado, auto-merge desactivado. El mantenedor creó el ruleset activo `main protection` (30138579) antes del bootstrap: objetivo en la rama predeterminada, lista de bypass vacía, eliminación y force push bloqueados, PR obligatorio con cero aprobaciones e hilos de revisión resueltos, squash como único método de merge, historial lineal y una regla de status checks obligatorios con lista vacía y política no estricta hasta que existan los nombres reales; el 01C añade los checks y activa la política estricta. Cero PRs, ejecuciones de workflow, tags o releases antes del bootstrap. No se autoriza ninguna release, tag, activación de consumidor ni cambio entre repositorios.

- Base: `c0a1807a6308f08501585dbeb9e5c83eee13e778`
- Tree: `8df5e97b93c2687758ccc3c9cc39e3c1289ed90a`
- Repositorio: `RamonRDR/fastapi-study-guide`
- Perfil: Standard

Los validadores y sus pruebas usan solo la biblioteca estándar de Python. El smoke de FastAPI instala el lock con hashes (FastAPI 0.168.4, uvicorn 0.58.0, Pydantic 2.14.4; 14 paquetes) en un entorno virtual aislado y ejecuta casos fijos en loopback; las versiones de Python, paquetes y plataformas más allá de los runners del CI no están certificadas. Los resultados del CI, el Codex Review, la auditoría previa al merge y las evidencias posteriores al merge siguen pendientes.

## Cierre de los Sprints 01B y 01C

El PR #1 (HEAD `b8bcc1b`) pasó el CI en los tres runners con los dos jobs (run 50862567279), el Codex Review del HEAD exacto sin hallazgos y la auditoría previa al merge separada. Intentos anteriores en `54aa4d4` dejaron los jobs de macOS cancelados en la cola antes de cualquier paso; ahora `FastAPI Smoke` espera a `Repository Quality` (`needs`), y no se desactivó ningún check. Tras la autorización explícita, se fusionó por squash como `5d2149c`; el CI posterior al merge en `main` pasó (run 50865313264) y la rama se eliminó. Después, el mantenedor añadió los seis nombres de check (`Repository Quality` y `FastAPI Smoke` en ubuntu-latest, windows-latest y macos-latest) como checks obligatorios con la política estricta; la relectura del 2026-12-21 confirmó los checks, la lista de bypass vacía y las demás reglas sin cambios.

## Reescritura del historial por el mantenedor

El 2026-12-21, el mantenedor reescribió los tres commits de `main` con un force push para sustituir los trailers de coautoría por `Generated-by: Automation tool`. Los trees no cambiaron: los archivos de creación ahora son `13ca23d506b60abf7ba70934bf13e50a8ed733f2` (tree `8df5e97b93c2687758ccc3c9cc39e3c1289ed90a`) y el bootstrap es `f721db4e21d2141292a4ae1c28e2e48e70bd6b5e` (tree `72b2570e76baa11273964ffa3418f480ffef6e8c`). Los commits reescritos ya no están firmados. El ruleset se releyó después con las cinco reglas, la política estricta y sin bypass.

## Candidato del Sprint 01D

Añade el manifiesto planificado (13 módulos, 106 entradas, ninguna publicada), el schema y el validador solo con la biblioteca estándar con 27 fixtures negativas, los contratos preliminares en los tres idiomas y el esqueleto del Inventory Service 0.1.0: rutas de solo lectura sobre un conjunto de datos ficticio, servidas por uvicorn en `127.0.0.1` y comprobadas por ocho casos fijos de contrato con `urllib`. Los pasos nuevos se ejecutan dentro de los jobs existentes, así que los nombres de los checks obligatorios no cambian, y no se añadió ninguna dependencia. El CI, el Codex Review, la auditoría previa al merge y las evidencias posteriores al merge siguen pendientes.

## Cierre del Sprint 01D

El PR #2 (HEAD `fe35d71`) pasó los seis checks obligatorios (run 50881440258), el Codex Review del HEAD exacto sin hallazgos y la auditoría previa al merge separada. Tras la autorización explícita, se fusionó por squash como `5f7b0094a6e830ee2f81f2d3b05fadbe34535a64` (tree `ae549519fc1a7ff4f1dca3c9d7f0bb01322f2d2c`, idéntico al del HEAD, un único parent, firma verificada). El CI posterior al merge en `main` pasó (run 50886654595), la rama se eliminó y el ruleset se releyó sin cambios.
