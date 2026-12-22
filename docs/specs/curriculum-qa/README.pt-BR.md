# Sprint 18 · QA final do currículo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: uma última revisão de qualidade do guia publicado, antes da identidade visual, da apresentação e da release. Esta sprint adiciona `scripts/curriculum_qa.py`, uma verificação somente leitura que mantém os três idiomas alinhados e os endereços dentro de uma política, executa essa verificação no CI, registra a revisão e corrige o que ela encontrou. Ela muda quatro frases das lições. Nenhuma entrada, ID, caminho, exemplo, caso fixo, dependência ou lock muda.

## Método

A verificação mecânica lê todos os arquivos Markdown versionados: 454 documentos em 151 grupos de três idiomas, com as 106 entradas do currículo, e o modelo de pull request em inglês. Em cada grupo, o número de linhas, os níveis dos títulos e os blocos de código precisam ser iguais. Um bloco marcado como `text` pode ser traduzido; qualquer outro precisa ser idêntico, byte a byte. Nas páginas do currículo, o código dentro do texto também precisa ser igual. Os arquivos precisam ficar em um subconjunto de Markdown que a verificação consegue comparar, sem HTML. Os 990 endereços precisam ser locais, um nome reservado para exemplos, um arquivo SQLite de prática, a documentação do JSON Schema ou o endereço para clonar este repositório. Marcas de texto inacabado são recusadas. As outras verificações do CI continuam sem mudança: elas executam as lições, os projetos, as entradas de referência, as respostas e os códigos revisados.

A revisão humana começou pelas partes que fazem afirmações técnicas. Os conceitos, os erros comuns e as notas de segurança das 78 lições foram lidos nos três idiomas. Os cenários, as instruções e as rubricas dos 8 projetos, as 100 entradas de referência, as 36 questões de quiz, os 12 desafios, as 24 respostas de entrevista e as 3 entrevistas simuladas foram lidos em inglês. Afirmações duvidosas foram testadas com as versões do lock.

## Achados

| ID | Severidade | Onde | Observado | Correção |
| --- | --- | --- | --- | --- |
| QA18-001 | Maior | M06, CORS, erros comuns | O texto dizia que `*` não funciona junto com credenciais. Na versão instalada, o middleware passa a aceitar a origem de quem pede, então qualquer página poderia ler respostas privadas | O perigo é explicado, com o nome da opção |
| QA18-002 | Menor | M02, básico do Pydantic, erros comuns | O texto dizia que um atributo sem anotação de tipo não vira um campo. O Pydantic se recusa a criar a classe | Reescrito com um exemplo |
| QA18-003 | Menor | M00, ambiente Python, conceitos | O texto citava só o FastAPI e o Uvicorn como pacotes diretos, mas o arquivo tem dez desde sprints posteriores | As outras bibliotecas são citadas |
| QA18-004 | Menor | M02, tipos de campo, espanhol | Uma lição usava uma palavra para centavos diferente do resto do guia | A mesma palavra em todo lugar |

A primeira execução da verificação deu 63 avisos, e nenhum era um erro do guia: eles vinham de regras copiadas de outro guia, como a recusa de endereços SQLite e do SKU fictício XXX-999. As regras foram adaptadas, com testes para o que ainda precisa ser recusado. A comparação dos idiomas não encontrou nenhuma diferença.

## Evidência e limitações

Foram testadas 23 mutações, cada uma desligando uma regra, e um teste percebe todas. O workflow também roda manualmente no Ubuntu, no Windows e no macOS nesta sprint, porque as lições a partir da Sprint 07 ainda não tinham resultado no macOS; o resultado fica registrado no pull request. O commit exato da release precisa da própria execução nos três sistemas.

Não verificados: cada frase fora das seções acima, se a documentação externa está no ar, e a qualidade da tradução por uma pessoa revisora nativa de espanhol.

## Critérios de aceite

- [x] AC-18.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-18.02 · Especificação trilíngue com método, achados e limitações
- [x] AC-18.03 · Verificação somente leitura de todo arquivo Markdown versionado, no CI
- [x] AC-18.04 · Os três idiomas têm as mesmas linhas, títulos, blocos de código e código no texto do currículo
- [x] AC-18.05 · Endereços dentro da política e nenhum texto inacabado
- [x] AC-18.06 · Revisão humana registrada com a sua cobertura
- [x] AC-18.07 · Cada achado corrigido nos idiomas que ele afeta
- [x] AC-18.08 · IDs, caminhos, exemplos, casos fixos, dependências e lock de referência inalterados
- [x] AC-18.09 · Testes da verificação, com mutações
- [x] AC-18.10 · Execução manual no Ubuntu, no Windows e no macOS, com o resultado no pull request
- [x] AC-18.11 · Checks obrigatórios com logs reais, Codex Review no HEAD exato e auditoria separada
- [x] AC-18.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #20 (HEAD `6cd13ef`) passou nos checks obrigatórios (run 51198208980, tentativa 1), no Codex Review do HEAD exato sem achados e na auditoria separada. Foi mergeado por squash com autorização explícita como `022fcc185a918085db25e60609cf142e2479f980` (tree `8caa1d6f304ba3fa5241c3a910efc24ecf690e0f`). O CI pós-merge passou (run 51201905181, tentativa 1).
