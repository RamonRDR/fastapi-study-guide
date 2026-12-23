# Sprint 17 · Fundação do Learning Hub

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: o lado do guia na integração com o Learning Hub, e nada mais. Esta sprint adiciona `schemas/revision-lock.schema.json` (lock 1.0.0), um lock de referência em `tests/fixtures/learning-hub/reference-lock.json`, o consumidor somente leitura `scripts/learning_hub_consumer.py` com seus testes, um passo de CI e o [contrato de integração](integration-contract.pt-BR.md). O desenho é o mesmo do HTTP & API Study Guide, que o Learning Hub já usa. Não há dependência nova nem mudança no currículo. O registro do Learning Hub, os outros guias e o site não mudam, e nada é lançado: a integração depois da release precisa de aprovação separada.

## Conteúdo fixado

O lock de referência aponta para a release v1.0.0: commit `d1bb4a77bfd2480849cd7ad2f5ff95f77429238a`, tree `1a26171c122a07c8f183e271a92fae760ebb08aa`, 830 arquivos regulares e 3.919.653 bytes, com 13 módulos e 106 entradas publicadas. Até a release, ele apontava para a `main` depois da Sprint 16 (`211588b`); os oito IDs de blob são os mesmos nos dois commits. Ele trava os IDs de blob do Git de oito arquivos de dados, o manifesto 0.1.0 e o contrato 0.1.0 do Inventory Service. É um dado para testes e CI, não um lock ativo de um site, e não aponta para o commit que o adiciona.

## Escopo da evidência

Os testes montam repositórios descartáveis com comandos do Git e provam cada rejeição: formato e versões do lock, revisões ausentes e misturadas, symlinks, submódulos e arquivos executáveis, nomes inseguros e colisões, arquivos travados alterados e ausentes, bytes corrompidos, e limites de arquivos, bytes, tamanho, comprimento do caminho e tempo, um lock com aninhamento demais e uma falha da pasta temporária. Com o guia real fixado, eles mudam um arquivo por vez (uma lição, uma página de referência, uma página de quiz, uma página de mock, um banco de questões, o status do guia e uma entrada ainda planejada) e exigem uma rejeição. Também conferem que o repositório não muda, que não sobra nenhuma pasta temporária, e um rollback local: um candidato quebrado mantém o lock atual, um candidato válido só é escolhido depois de passar, e a volta dá o mesmo inventário. O CI baixa o histórico completo e falha se o commit fixado não estiver lá.

Foram testadas 22 mutações, cada uma desligando uma verificação: um teste percebe 20 delas. As outras duas são segundas barreiras: outra verificação para o mesmo caso antes ou logo depois. Não verificados: a assinatura dos commits, porque um ID do Git não é uma assinatura; programas hostis que mudem a pasta temporária ao mesmo tempo; a qualidade dos textos, que pessoas revisam; e a integração real no Learning Hub.

## Critérios de aceite

- [x] AC-17.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-17.02 · Especificação trilíngue e contrato de integração 1.0.0
- [x] AC-17.03 · Schema do lock 1.0.0 com formato estrito, versões exatas e oito arquivos travados
- [x] AC-17.04 · Lock de referência com o commit aprovado depois da Sprint 16, não ativo e sem apontar para si mesmo
- [x] AC-17.05 · Só ferramentas confiáveis; o conteúdo do snapshot nunca é baixado como cópia de trabalho, importado ou executado
- [x] AC-17.06 · Objetos do Git por ID completo, sem objetos de substituição, busca tardia ou rede
- [x] AC-17.07 · Só arquivos regulares em caminhos seguros, com limites de arquivos, bytes, tamanho e tempo
- [x] AC-17.08 · Pasta temporária privada e descartável, inventário exato e repositório inalterado
- [x] AC-17.09 · Verificações de currículo, referência, avaliação e entrevistas nos bytes copiados
- [x] AC-17.10 · Caso real positivo, casos negativos e rollback local
- [x] AC-17.11 · Checks obrigatórios com logs reais, Codex Review no HEAD exato e auditoria separada
- [x] AC-17.12 · Squash autorizado e encerramento pós-merge, sem mudança no registro, em outro guia, no site ou em uma release

## Encerramento

O PR #19 (HEAD `4ca4ff8`) passou nos checks obrigatórios (run 51195323514, tentativa 1), no Codex Review do HEAD exato depois de três achados resolvidos e na auditoria separada. Foi mergeado por squash com autorização explícita como `7799a14ce2938ba2375b1a54e23d80ab825072f5` (tree `10b036190dae7a4f810b1aa0652808c5114972df`). O CI pós-merge passou (run 51197246081, tentativa 1).
