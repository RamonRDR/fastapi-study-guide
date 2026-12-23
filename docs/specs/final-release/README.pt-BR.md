# Sprint 21 · Release final v1.0.0

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as [notas da release](../../releases/v1.0.0.pt-BR.md) em três idiomas, o changelog da versão 1.0.0, a versão no README e a política de segurança atualizada. Não há mudança nas lições, projetos, referência, avaliações, Inventory Service ou lock de dependências.

## Ordem da publicação

1. O pull request passa pelos checks obrigatórios, pelo Codex Review e por uma auditoria separada, e o mantenedor autoriza o squash.
2. Uma execução manual do commit exato da `main` passa no Ubuntu, Windows e macOS ([ADR-0010](../../adr/0010-platform-compatibility.pt-BR.md)).
3. O mantenedor salva os topics e a imagem de preview nas configurações do GitHub.
4. Com outra autorização, a tag anotada `v1.0.0` é criada nesse commit e, depois, a GitHub Release. A tag não é movida depois disso.
5. Um último pull request aponta o lock de referência para a release e registra o encerramento.

Até o quarto passo, a versão 1.0.0 é uma candidata. A integração com o Learning Hub não faz parte desta sprint e precisa de autorização própria.

## Critérios de aceite

- [ ] AC-21.01 · Encerramento da sprint anterior registrado e governança inalterada
- [ ] AC-21.02 · Notas da release em três idiomas com a mesma estrutura
- [ ] AC-21.03 · Números das notas comparados com o manifesto e os catálogos por um teste
- [ ] AC-21.04 · Limitações conhecidas declaradas nas notas
- [ ] AC-21.05 · Changelog com a versão 1.0.0 e o histórico de desenvolvimento
- [ ] AC-21.06 · Nenhuma mudança no currículo, na prática ou nas dependências
- [ ] AC-21.07 · Checks obrigatórios com logs reais, Codex Review no HEAD exato e auditoria separada
- [ ] AC-21.08 · Squash autorizado e `main` verificada
- [ ] AC-21.09 · Execução manual do commit exato no Ubuntu, Windows e macOS
- [ ] AC-21.10 · Topics e imagem de preview salvos pelo mantenedor
- [ ] AC-21.11 · Tag anotada e GitHub Release autorizadas no commit verificado
- [ ] AC-21.12 · Lock de referência na release e encerramento registrado
