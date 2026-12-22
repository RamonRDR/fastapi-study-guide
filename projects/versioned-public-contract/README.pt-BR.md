# Versioned Public Contract

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Publicar um contrato OpenAPI documentado e versionado com um plano de depreciação

## Pré-requisitos

[Testes de contrato e de regressão](../../modules/m07/contract-regression-tests/README.pt-BR.md), [Depreciação e sunset](../../modules/m09/deprecation/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório. Nível recomendado: Sênior.

## Cenário

Parceiros da loja já usam a versão 1. Ela dá o preço como número decimal e não mostra a quantidade. Você vai publicar a versão 2 com um contrato melhor, sem quebrar ninguém, e anunciar o fim da versão 1.

## Instruções

Trabalhe na pasta `projects/versioned-public-contract/start`. O arquivo `test_project.py` é fixo: não o mude.

1. Leia `start/contract.json`. É o contrato que os parceiros revisaram: não o mude.
2. Mantenha as respostas da versão 1 exatamente como estão.
3. Crie `/v2/products/{sku}`, com o preço como um objeto com `cents` e `currency`, e com a quantidade.
4. Crie `/v2/products` com `items`, `total`, `limit` de 1 a 100 e `offset`.
5. Marque a versão 1 como obsoleta e envie `Deprecation`, `Sunset` e um `Link` para a sucessora nas respostas dela. O fim vem depois do aviso. Use datas fictícias.
6. Dê operation IDs estáveis e documente o resumo, a descrição, as tags, os parâmetros, os campos e o 404 de cada operação.
7. Mude a versão do documento para 2.0.0.
8. Escreva, para os parceiros, um plano curto com as datas, o que muda e como migrar.

## Resultados esperados

Antes do trabalho, os testes fixos terminam com este resumo:

```text
6 failed, 2 passed
```

Os dois testes que passam no começo protegem a versão 1. Se um deles falhar, um parceiro teria um problema.

Quando o projeto estiver pronto, todos passam. A solução de referência termina com este resumo:

```text
8 passed
```

## Validação

Rode os testes fixos do seu trabalho na pasta do repositório, depois de cada passo:

```bash
python -m pytest -q projects/versioned-public-contract/start
```

Leia também o `/docs` como alguém que nunca viu a API. O plano do último passo não é testado: avalie-o com a rubrica.

Olhe `projects/versioned-public-contract/solution` só depois de terminar. É uma resposta possível, não a única. Para rodar os testes dela:

```bash
python -m pytest -q projects/versioned-public-contract/solution
```

## Rubrica

Avalie o seu próprio trabalho. Dê os pontos completos só quando puder mostrar a evidência. A partir de 80 pontos, com todos os testes fixos passando, o projeto está pronto.

| Critério | Pontos |
|---|---:|
| Todos os testes fixos passam, sem mudanças nos arquivos fixos | 40 |
| As versões compartilham os dados e as regras, e só o contrato é diferente | 15 |
| O plano tem datas, um jeito de medir quem ainda usa a versão 1 e um exemplo de migração | 15 |
| O documento responde às perguntas de um cliente novo | 15 |
| Uma mudança que quebra o contrato faria um teste falhar | 15 |

## Segurança

Um contrato público é uma promessa. Não documente rotas nem campos internos e use só dados fictícios nos exemplos.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Tested Service Layer](../tested-service-layer/README.pt-BR.md) · [Próximo: Production Readiness Review](../production-readiness-review/README.pt-BR.md)
