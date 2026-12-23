# Compatibilidad de plataforma y Python

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después de su squash autorizado. Las afirmaciones de implementación siguen limitadas a evidencias verificadas.

Python 3.12 es la versión verificada en el CI en Ubuntu, Windows y macOS. Python 3.11 es el mínimo declarado, porque el FastAPI fijado lo exige, y sigue sin verificar hasta que el CI lo cubra. Los comandos se muestran para Bash/Zsh y PowerShell donde difieren (activación del entorno virtual, variables de entorno y rutas). Una plataforma, versión de Python o versión de paquete solo se admite con evidencia del CI; lo demás se marca como no verificado.

Revisión del 2026-12-22, aceptada solo después de su squash autorizado: Ubuntu y Windows se verifican y son obligatorios en cada pull request y en `main`. macOS se verifica con una ejecución semanal en `main` y con una ejecución manual antes de cada release, y no es un check obligatorio. Motivo: muchas veces GitHub no tenía un runner de macOS disponible, y los jobs esperaban mucho más de lo que se ejecutaban. Consecuencia: un error que solo ocurre en macOS puede descubrirse después de un merge. Una release necesita una ejecución manual de su commit exacto que haya pasado en los tres sistemas.

Excepción del 2026-12-23, aceptada por el mantenedor para la v1.0.0: en la ejecución manual del commit de la release (run 51210635523), Ubuntu y Windows pasaron por completo y, en macOS, Repository Quality pasó, pero FastAPI Smoke no empezó en tres intentos, porque GitHub no tenía un runner de macOS disponible. El mismo job había pasado en macOS en el Sprint 18 (run 51198523237), y nada de lo que ejecuta cambió después. La regla sigue igual para las próximas releases.

Segunda revisión del 2026-12-23, aceptada solo después del squash autorizado: macOS sale del CI. Repository Quality y FastAPI Smoke se ejecutan en Ubuntu y Windows en cada pull request, en `main` y en ejecuciones manuales; no hay ejecución semanal. Esto reemplaza las reglas de macOS de la revisión anterior. Motivo: los jobs de macOS quedaban esperando un runner y retenían las releases. Consecuencia: un error que solo ocurre en macOS puede no encontrarse, y macOS queda sin verificar de ahora en adelante. Una release necesita que el commit exacto pase en Ubuntu y Windows. Los resultados anteriores en macOS quedan como evidencia histórica.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
