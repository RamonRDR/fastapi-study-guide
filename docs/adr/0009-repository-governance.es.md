# Gobernanza del repositorio y CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después de su squash autorizado. Las afirmaciones de implementación siguen limitadas a evidencias verificadas.

Cada PR: aprobación del alcance, línea base verificada, rama autorizada, implementación/pruebas, PR, logs de Actions, Codex Review en el HEAD exacto, corrección y revalidación de hallazgos, Final Pre-Merge Audit separada, autorización explícita de squash, squash, verificación posterior al merge (CI de main, commit, tree, parent, rama y protección) y cierre. Sin push directo a main, auto-merge, bypass, force push ni hilos de revisión sin resolver. Conventional Commits en inglés; autoría noreply del mantenedor; verificar los metadatos reales. Señal verde no es autorización. El mantenedor creó el ruleset activo `main protection` antes del PR de bootstrap (PR obligatorio, solo squash, historial lineal, conversaciones resueltas, sin bypass, sin force push ni eliminación de main, ramas borradas automáticamente); los checks obligatorios estrictos los añade el administrador solo después de que sus nombres reales aparezcan en el CI, y se releen antes de continuar. Nunca desactivar checks para hacer merge. El CI ejecuta dos jobs en Ubuntu, Windows y macOS: Repository Quality (solo biblioteca estándar) y FastAPI Smoke (lock con hashes en un entorno virtual aislado), que se ejecuta después de Repository Quality para que los jobs de macOS no compitan por un runner; las actions se fijan por SHA, con permisos de solo lectura y timeouts.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
