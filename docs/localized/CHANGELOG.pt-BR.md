# Changelog

[English](../../CHANGELOG.md) · [Português](CHANGELOG.pt-BR.md) · [Español](CHANGELOG.es.md)

## Não publicado

- Atualização do Learning Hub: o bloco do hub no README agora também vincula Software Testing, e o [registro de guias relacionados](../specs/learning-hub-foundation/related-guides.pt-BR.md) cobre esse guia. Aulas, catálogos, tags e releases não mudam.

## 1.1.0

[Notas da release](../releases/v1.1.0.pt-BR.md)

- Simulados de entrevista: cada parte dos três simulados que o banco de perguntas não responde agora tem uma resposta de exemplo, nos três idiomas, na seção para quem entrevista. Tarefas, código, critérios e tempos não mudam.
- CI: roda só no Ubuntu e no Windows. O job de macOS e a execução semanal foram removidos, porque muitas vezes o GitHub não tinha runner de macOS disponível ([ADR-0010](../adr/0010-platform-compatibility.pt-BR.md)). O macOS não é mais verificado. As aulas não mudam.
- Integração com o Learning Hub: o guia está registrado no Learning Hub, e os outros guias e o perfil do mantenedor têm links para ele. O README tem um link para um novo [registro de guias relacionados](../specs/learning-hub-foundation/related-guides.pt-BR.md), que liga os temas aos outros cinco guias. Aulas e catálogos não mudam.

## 1.0.0

[Notas da release](../releases/v1.0.0.pt-BR.md)

A primeira versão tem o currículo completo em três idiomas, o Inventory Service e as suas pastas de prática, os projetos, a referência, as avaliações, o contrato de integração e a identidade visual V1.

### Histórico de desenvolvimento

- Versão 1.0.0 publicada em 2026-12-23 (`d1bb4a7`). O lock de referência agora aponta para a release.
- Candidato da Sprint 21: notas da release em três idiomas, com os números comparados com o currículo, e a versão no README; nenhuma mudança no currículo.
- Sprint 20 mergeada (`126aba1`).
- Candidato da Sprint 20: README no padrão do Learning Hub em três idiomas, uma página gerada com as 106 entradas e uma verificação offline de títulos, links, contagens e versões; nenhuma dependência nova.
- Sprint 19 mergeada (`38cf858`).
- Candidato da Sprint 19: identidade visual V1, com um raio rosa escolhido pelo mantenedor, 22 arquivos originais, 21 badges compartilhados e uma verificação offline de arquivos, origem e números do card; nenhuma dependência nova.
- Sprint 18 mergeada (`022fcc1`).
- Candidato da Sprint 18: revisão final do currículo nos três idiomas, com quatro correções nas lições (uma delas sobre CORS com credenciais), e uma verificação somente leitura de idiomas, endereços e texto inacabado no CI; nenhuma dependência nova.
- Sprint 17 mergeada (`7799a14`).
- Candidato da Sprint 17: contrato de integração com o Learning Hub 1.0.0, schema do lock de revisão, um consumidor somente leitura que confere um commit fixado sem executá-lo, e testes locais de rollback; nenhuma mudança no currículo e nenhuma dependência nova.
- Sprint 16 mergeada (`211588b`).
- Candidato da Sprint 16: três entrevistas simuladas de 30, 45 e 60 minutos com cronogramas, revisões de código e rubricas, em três idiomas; as 106 entradas planejadas estão publicadas; nenhuma dependência nova.
- Sprint 15 mergeada (`d2702b1`).
- Candidato da Sprint 15: 24 perguntas de entrevista técnica com respostas de exemplo, rubricas para autoavaliação e perguntas de continuação, em três idiomas; nenhuma dependência nova.
- Sprint 14 mergeada (`6d7386b`).
- Candidato da Sprint 14: 36 questões de quiz com correção determinística e 12 desafios conferidos por casos fixos, em três idiomas; nenhuma dependência nova.
- Sprint 13 mergeada (`9b31daf`).
- Candidato da Sprint 13: a referência do FastAPI do M11, com 100 entradas em 12 categorias e três idiomas (36 arquivos), gerada de um só catálogo, com exemplos executados; nenhuma dependência nova.
- Sprint 12 mergeada (`6644b47`).
- Candidato da Sprint 12: oito projetos práticos do M10 em três idiomas (24 arquivos), com pastas start e solution, testes fixos, rubricas e um smoke de projetos; nenhuma dependência nova.
- Sprint 11 mergeada (`4622ec2`).
- Candidato da Sprint 11: sete lições do M09 em três idiomas (21 arquivos), com pastas de exemplos, start e solution e casos fixos; nenhuma dependência nova.
- Sprint 10 mergeada (`8755314`).
- Candidato da Sprint 10: sete lições do M08 em três idiomas (21 arquivos), com pastas de exemplos, start e solution e casos fixos; nenhuma dependência nova.
- Sprint 09 mergeada (`0dc1dd4`).
- Candidato da Sprint 09: sete lições do M07 em três idiomas (21 arquivos), com pastas de exemplos, start e solution e casos fixos; httpx2 2.18.1 e pytest 9.2.0 entram no lock com hashes, e o smoke de lições executa os comandos de teste fixos.
- Sprint 08 mergeada (`f7797d0`).
- Candidato da Sprint 08: nove lições do M06 em três idiomas (27 arquivos), com pastas de exemplos, start e solution e casos fixos; PyJWT 2.15.1, pwdlib 0.4.2 com argon2-cffi 25.1.0 e python-multipart 0.0.37 entram no lock com hashes, e o smoke de lições acompanha o token de cada login.
- Sprint 07 mergeada (`97a3e76`).
- Candidato da Sprint 07: nove lições do M05 em três idiomas (27 arquivos), com pastas de exemplos, start e solution e casos fixos; SQLAlchemy 2.1.10 e Alembic 1.20.1 entram no lock com hashes, e o smoke de lições executa comandos fixos de migration em arquivos SQLite descartáveis.
- O macOS sai dos checks obrigatórios: roda semanalmente na `main` e manualmente antes de cada release; pull requests e `main` rodam no Ubuntu e no Windows (ADR-0010).
- Sprint 06 mergeada (`c6a541d`).
- Candidato da Sprint 06: sete lições do M04 em três idiomas (21 arquivos), com pastas de exemplos, start e solution e casos fixos; o smoke de lições também lê valores de headers de arquivos de requisição. Nenhuma dependência muda.
- Sprint 05 mergeada (`5f7fec3`).
- Candidato da Sprint 05: sete lições do M03 em três idiomas (21 arquivos), com pastas de exemplos, start e solution e casos fixos; nenhuma dependência muda.
- Sprint 04 mergeada (`18a43f3`).
- Candidato da Sprint 04: nove lições do M02 em três idiomas (27 arquivos), com pastas de exemplos, start e solution e casos fixos; nenhuma dependência muda.
- Sprint 03 mergeada (`b95bb35`).
- Candidato da Sprint 03: oito lições do M01 em três idiomas (24 arquivos), com pastas de exemplos, start e solution e casos fixos; um smoke de lições único para todos os módulos a partir do M01.
- Sprint 02 mergeada (`421aa35`).
- Candidato da Sprint 02: oito lições do M00 em três idiomas (24 arquivos), pastas start e solution do M00, smoke fixo do M00 com urllib e curl, testes de publicação e das lições; status do guia in-progress.
- Sprint 01D mergeada (`5f7b009`); Sprint 01 concluída.
- Candidato da Sprint 01D: manifesto planejado do currículo (13 módulos, 106 entradas), schema, validador do currículo e fixtures negativas, contratos preliminares, esqueleto só de leitura do Inventory Service 0.1.0 com casos fixos de contrato.
- Sprint 01B mergeada (`5d2149c`, reescrito como `f721db4`); checks obrigatórios estritos da Sprint 01C configurados.
- Candidato da Sprint 01B: documentos de fundação, dez ADRs, configuração do repositório, validador e testes de bootstrap, lock de dependências com hashes, smoke fixo do FastAPI em loopback e CI no Ubuntu, Windows e macOS. Nenhuma release ou tag criada.
