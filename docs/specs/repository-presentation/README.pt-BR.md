# Sprint 20 · README e apresentação do repositório

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: o README em três idiomas no padrão dos outros guias, uma página com o [currículo completo](../../curriculum.pt-BR.md) e a verificação `scripts/presentation.py` no CI. Não há mudança nas lições, projetos, referência ou avaliações, nem dependência nova.

## Decisão

A primeira parte de cada README é gerada: o slogan, o banner, os botões de idioma, os links para o Learning Hub e para os outros guias, os links do autor, os badges técnicos e a tabela dos módulos. Os títulos, links, contagens e versões vêm do manifesto, dos catálogos e do lock com hashes, então não ficam desatualizados sem um erro. O texto entre essas partes é escrito à mão.

O README antigo listava as 106 entradas. A lista foi para uma página própria, também gerada, e o README mostra uma linha para cada módulo.

HTML continua proibido no guia. A única exceção é a parte gerada exata dos três READMEs, e o mesmo vale para os endereços externos dos badges.

## Escopo da evidência

Os números de testes nos badges são um snapshot de uma execução na `main`, com link e data; eles não mudam sozinhos. O badge do macOS não tem número: esse sistema executa uma vez por semana e antes de cada release ([ADR-0010](../../adr/0010-platform-compatibility.pt-BR.md)).

Não verificados: as imagens do shields.io e do GitHub, que vêm de fora do repositório, e a aparência do README em cada aplicativo. Os topics e a imagem de preview são configurações do GitHub que só o mantenedor pode salvar.

## Critérios de aceite

- [x] AC-20.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-20.02 · README em três idiomas com a mesma estrutura
- [x] AC-20.03 · Slogan, banner, botões de idioma e links para o Learning Hub e os guias
- [x] AC-20.04 · Badges técnicos com evidência verificável e sem afirmação falsa
- [x] AC-20.05 · Tabela com os 13 módulos, primeiras entradas e contagens do manifesto
- [x] AC-20.06 · Página com as 106 entradas em três idiomas
- [x] AC-20.07 · Como estudar, pré-requisitos e uso seguro explicados
- [x] AC-20.08 · Sem alegação de afiliação, com autoria e licença visíveis
- [x] AC-20.09 · HTML e endereços externos limitados às partes geradas exatas
- [x] AC-20.10 · Testes da verificação para partes alteradas, ausentes e duplicadas
- [x] AC-20.11 · Checks obrigatórios com logs reais, Codex Review no HEAD exato e auditoria separada
- [x] AC-20.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #22 (HEAD `24abc0e`) passou nos checks obrigatórios (run 51205374804, tentativa 1), no Codex Review do HEAD exato depois de um achado corrigido e na auditoria separada. Foi mergeado por squash com autorização explícita como `126aba1372d3c5904c00fcbb4de8add9a044858b` (tree `ae97e236e7ce845574576f71a4615c3f8789d04c`). O CI pós-merge passou (run 51206407283, tentativa 1).
