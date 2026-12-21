# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Estado actual: candidato del Sprint 01B; nada de lo siguiente es una aceptación final.

Línea base verificada el 2026-12-21 mediante la API de GitHub: repositorio público, licencia MIT, rama predeterminada `main`. El commit raíz `dc78d8d` lo creó GitHub junto con el repositorio (solo el README, firma válida), con autoría noreply. A pedido del mantenedor, el 2026-12-21, los archivos de creación que faltaban en el commit raíz (el `LICENSE` MIT y la plantilla `.gitignore` de Python de GitHub) se enviaron directamente a `main` como `c0a1807`, antes de que existiera cualquier ruleset, con autoría noreply y sin firma. La descripción, el sitio y los seis topics iniciales (fastapi, learning-hub, multilingual, open-source, python, study-guide) los definió el mantenedor y se releyeron. Configuración: solo squash merge, borrado automático de ramas activado, auto-merge desactivado. El mantenedor creó el ruleset activo `main protection` (30138579) antes del bootstrap: objetivo en la rama predeterminada, lista de bypass vacía, eliminación y force push bloqueados, PR obligatorio con cero aprobaciones e hilos de revisión resueltos, squash como único método de merge, historial lineal y una regla de status checks obligatorios con lista vacía y política no estricta hasta que existan los nombres reales; el 01C añade los checks y activa la política estricta. Cero PRs, ejecuciones de workflow, tags o releases antes del bootstrap. No se autoriza ninguna release, tag, activación de consumidor ni cambio entre repositorios.

- Base: `c0a1807a6308f08501585dbeb9e5c83eee13e778`
- Tree: `8df5e97b93c2687758ccc3c9cc39e3c1289ed90a`
- Repositorio: `RamonRDR/fastapi-study-guide`
- Perfil: Standard

Los validadores y sus pruebas usan solo la biblioteca estándar de Python. El smoke de FastAPI instala el lock con hashes (FastAPI 0.168.4, uvicorn 0.58.0, Pydantic 2.14.4; 14 paquetes) en un entorno virtual aislado y ejecuta casos fijos en loopback; las versiones de Python, paquetes y plataformas más allá de los runners del CI no están certificadas. Los resultados del CI, el Codex Review, la auditoría previa al merge y las evidencias posteriores al merge siguen pendientes.
