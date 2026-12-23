# Sprint 19 · Identidade visual

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: a identidade visual V1 do guia. Esta sprint adiciona 22 arquivos originais (11 imagens, cada uma em SVG e PNG), 21 badges compartilhados com os outros guias, a página dos [arquivos](../../assets/learning-hub/README.pt-BR.md), a [origem e o SHA-256](asset-provenance.json) de cada arquivo e a verificação `scripts/validate_assets.py` no CI. O README ainda não muda: isso é a Sprint 20. Não há mudança no currículo nem dependência nova.

## Decisão

O mantenedor recebeu quatro opções em uma folha, em fundo escuro e claro e em tamanhos pequenos, e escolheu o raio em rosa, `#EC4899`. O hexágono, as chaves, o símbolo de código, o livro, os tamanhos e o desenho são os dos outros guias; mudam só o símbolo do centro e a cor. O logo oficial do FastAPI também tem um raio; este tem outra forma e outra cor, e nada sugere o apoio dos autores.

O rosa tem contraste de 5,37:1 com o fundo azul-marinho e de 3,37:1 com o claro, então é usado em formas, não em texto pequeno. Em 24 pixels, o livro e o símbolo de código perdem detalhe. As imagens têm o texto como formas, então não precisam de uma fonte.

## Escopo da evidência

A verificação lê cada arquivo com a biblioteca padrão: lista exata de arquivos, SHA-256, tamanho de cada imagem e uma lista fechada de elementos e atributos de SVG, sem scripts, endereços externos ou texto vivo (seis badges compartilhados mais antigos mantêm o texto original). O card mostra 13 módulos, 106 entradas, 8 projetos e 36 quizzes, e esses números são comparados com o currículo. Os badges compartilhados são iguais, byte a byte, aos do Learning Hub no commit indicado no arquivo de origem. Os arquivos PNG foram exportados dos SVG com o Chromium.

Não verificados: como cada site mostra a imagem de preview, que o mantenedor precisa enviar nas configurações do GitHub, e a opinião de leitores sobre a arte.

## Critérios de aceite

- [x] AC-19.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-19.02 · Arte escolhida pelo mantenedor antes da implementação
- [x] AC-19.03 · Mesma geometria e desenho dos outros guias
- [x] AC-19.04 · 22 arquivos originais, em SVG e PNG, com os tamanhos aprovados
- [x] AC-19.05 · 21 badges compartilhados iguais à origem
- [x] AC-19.06 · Origem e SHA-256 de cada arquivo registrados
- [x] AC-19.07 · Arquivos SVG sem scripts, endereços externos ou texto vivo
- [x] AC-19.08 · Números do card comparados com o currículo
- [x] AC-19.09 · Página dos arquivos em três idiomas, com autoria e licenças
- [x] AC-19.10 · Testes da verificação para arquivos alterados, ausentes e a mais
- [x] AC-19.11 · Checks obrigatórios com logs reais, Codex Review no HEAD exato e auditoria separada
- [x] AC-19.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #21 (HEAD `595a3f8`) passou nos checks obrigatórios (run 51202849098, tentativa 1), no Codex Review do HEAD exato sem achados e na auditoria separada. Foi mergeado por squash com autorização explícita como `38cf8587abc72f60ce8a8ea9f659585c80dfc0fd` (tree `88e1dc3240a2ca7f5bccea3cb009c3c5c3ccdb8f`). O CI pós-merge passou (run 51204284530, tentativa 1).
