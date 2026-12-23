# Compatibilidade de plataforma e Python

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

Status: proposto no PR de bootstrap; aceito só depois do squash autorizado. Afirmações de implementação continuam limitadas a evidências verificadas.

O Python 3.12 é a versão verificada no CI no Ubuntu, Windows e macOS. O Python 3.11 é o mínimo declarado, porque o FastAPI fixado exige, e continua não verificado até o CI cobri-lo. Os comandos aparecem para Bash/Zsh e PowerShell onde diferem (ativação do ambiente virtual, variáveis de ambiente e caminhos). Uma plataforma, versão do Python ou versão de pacote só é suportada com evidência do CI; o resto é marcado como não verificado.

Revisão de 2026-12-22, aceita só depois do squash autorizado: Ubuntu e Windows são verificados e obrigatórios em todo pull request e na `main`. O macOS é verificado por uma execução semanal na `main` e por uma execução manual antes de cada release, e não é um check obrigatório. Motivo: muitas vezes o GitHub não tinha runner macOS disponível, e os jobs esperavam muito mais do que rodavam. Consequência: um erro que só acontece no macOS pode ser descoberto depois de um merge. Uma release precisa de uma execução manual do commit exato que tenha passado nos três sistemas.

Exceção de 2026-12-23, aceita pelo mantenedor para a v1.0.0: na execução manual do commit da release (run 51210635523), o Ubuntu e o Windows passaram por completo e, no macOS, o Repository Quality passou, mas o FastAPI Smoke não começou em três tentativas, porque o GitHub não tinha runner macOS disponível. O mesmo job tinha passado no macOS na Sprint 18 (run 51198523237), e nada do que ele executa mudou depois disso. A regra continua a mesma para as próximas releases.

Segunda revisão de 2026-12-23, aceita somente após o squash autorizado: o macOS sai do CI. Repository Quality e FastAPI Smoke rodam no Ubuntu e no Windows em cada pull request, na `main` e em execuções manuais; não há execução semanal. Isso substitui as regras de macOS da revisão anterior. Motivo: os jobs de macOS ficavam esperando um runner e seguravam as releases. Consequência: um erro que só acontece no macOS pode não ser encontrado, e o macOS fica sem verificação daqui em diante. Uma release precisa que o commit exato passe no Ubuntu e no Windows. Os resultados anteriores no macOS continuam como evidência histórica.

Revisar por meio de ADR revisado; preservar revisões anteriores.
