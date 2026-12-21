# Compatibilidad de plataforma y Python

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después de su squash autorizado. Las afirmaciones de implementación siguen limitadas a evidencias verificadas.

Python 3.12 es la versión verificada en el CI en Ubuntu, Windows y macOS. Python 3.11 es el mínimo declarado, porque el FastAPI fijado lo exige, y sigue sin verificar hasta que el CI lo cubra. Los comandos se muestran para Bash/Zsh y PowerShell donde difieren (activación del entorno virtual, variables de entorno y rutas). Una plataforma, versión de Python o versión de paquete solo se admite con evidencia del CI; lo demás se marca como no verificado.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
