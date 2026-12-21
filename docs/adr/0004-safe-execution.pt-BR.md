# Execução segura e menor privilégio

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

Status: proposto no PR de bootstrap; aceito só depois do squash autorizado. Afirmações de implementação continuam limitadas a evidências verificadas.

Os servidores de prática ficam só em `127.0.0.1`, em portas efêmeras ou documentadas, sem direitos de administrador. Os bancos SQLite ficam em diretórios temporários ou claramente descartáveis. Os dados são fictícios; chaves secretas e tokens são exemplos claramente marcados, e a configuração vem de variáveis de ambiente, nunca de valores versionados. Nenhuma credencial real, conta ou API de terceiros é usada nas lições, nos exercícios ou no CI, e os proxies são ignorados no loopback. Os smokes rodam só casos fixos; o código de quem estuda nunca é executado no CI nem num servidor. Operações destrutivas (apagar registros, remover tabelas, reverter migrations) são explicadas com o efeito e um caminho para restaurar.

Revisar por meio de ADR revisado; preservar revisões anteriores.
