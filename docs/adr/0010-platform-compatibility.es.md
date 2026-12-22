# Compatibilidad de plataforma y Python

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después de su squash autorizado. Las afirmaciones de implementación siguen limitadas a evidencias verificadas.

Python 3.12 es la versión verificada en el CI en Ubuntu, Windows y macOS. Python 3.11 es el mínimo declarado, porque el FastAPI fijado lo exige, y sigue sin verificar hasta que el CI lo cubra. Los comandos se muestran para Bash/Zsh y PowerShell donde difieren (activación del entorno virtual, variables de entorno y rutas). Una plataforma, versión de Python o versión de paquete solo se admite con evidencia del CI; lo demás se marca como no verificado.

Revisión del 2026-12-22, aceptada solo después de su squash autorizado: Ubuntu y Windows se verifican y son obligatorios en cada pull request y en `main`. macOS se verifica con una ejecución semanal en `main` y con una ejecución manual antes de cada release, y no es un check obligatorio. Motivo: muchas veces GitHub no tenía un runner de macOS disponible, y los jobs esperaban mucho más de lo que se ejecutaban. Consecuencia: un error que solo ocurre en macOS puede descubrirse después de un merge. Una release necesita una ejecución manual de su commit exacto que haya pasado en los tres sistemas.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
