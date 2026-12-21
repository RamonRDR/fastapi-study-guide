# Ejecución segura y mínimo privilegio

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después de su squash autorizado. Las afirmaciones de implementación siguen limitadas a evidencias verificadas.

Los servidores de práctica solo escuchan en `127.0.0.1`, en puertos efímeros o documentados, sin derechos de administrador. Las bases SQLite viven en directorios temporales o claramente desechables. Los datos son ficticios; las claves secretas y los tokens son ejemplos claramente marcados, y la configuración viene de variables de entorno, nunca de valores versionados. No se usan credenciales reales, cuentas ni APIs de terceros en las lecciones, los ejercicios ni el CI, y los proxies se omiten en loopback. Los smokes ejecutan solo casos fijos; el código de quien estudia nunca se ejecuta en el CI ni en un servidor. Las operaciones destructivas (borrar registros, eliminar tablas, revertir migraciones) se explican con su efecto y una forma de restaurar.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
