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

- [ ] AC-19.01 · Encerramento da sprint anterior registrado e governança inalterada
- [ ] AC-19.02 · Arte escolhida pelo mantenedor antes da implementação
- [ ] AC-19.03 · Mesma geometria e desenho dos outros guias
- [ ] AC-19.04 · 22 arquivos originais, em SVG e PNG, com os tamanhos aprovados
- [ ] AC-19.05 · 21 badges compartilhados iguais à origem
- [ ] AC-19.06 · Origem e SHA-256 de cada arquivo registrados
- [ ] AC-19.07 · Arquivos SVG sem scripts, endereços externos ou texto vivo
- [ ] AC-19.08 · Números do card comparados com o currículo
- [ ] AC-19.09 · Página dos arquivos em três idiomas, com autoria e licenças
- [ ] AC-19.10 · Testes da verificação para arquivos alterados, ausentes e a mais
- [ ] AC-19.11 · Checks obrigatórios com logs reais, Codex Review no HEAD exato e auditoria separada
- [ ] AC-19.12 · Squash autorizado e encerramento pós-merge
