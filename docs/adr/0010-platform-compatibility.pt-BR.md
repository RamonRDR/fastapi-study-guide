# Compatibilidade de plataforma e Python

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

Status: proposto no PR de bootstrap; aceito só depois do squash autorizado. Afirmações de implementação continuam limitadas a evidências verificadas.

O Python 3.12 é a versão verificada no CI no Ubuntu, Windows e macOS. O Python 3.11 é o mínimo declarado, porque o FastAPI fixado exige, e continua não verificado até o CI cobri-lo. Os comandos aparecem para Bash/Zsh e PowerShell onde diferem (ativação do ambiente virtual, variáveis de ambiente e caminhos). Uma plataforma, versão do Python ou versão de pacote só é suportada com evidência do CI; o resto é marcado como não verificado.

Revisar por meio de ADR revisado; preservar revisões anteriores.
