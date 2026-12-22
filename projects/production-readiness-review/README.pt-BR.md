# Production Readiness Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar a prontidão de segurança, desempenho, testes e contrato sem um deploy real

## Pré-requisitos

[Segredos, limites de taxa e hardening](../../modules/m06/secrets-and-hardening/README.pt-BR.md), [Workers, concorrência e limites](../../modules/m08/workers-and-concurrency/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório. Nível recomendado: Sênior.

## Cenário

Alguém diz que o serviço está pronto para produção, porque funciona no próprio computador. Você faz a revisão. Encontre o que daria errado, ordene por risco, corrija e diga se aprova. Nada é publicado neste projeto.

## Instruções

Trabalhe na pasta `projects/production-readiness-review/start`. O arquivo `test_project.py` é fixo: não o mude.

1. Leia `start/main.py` antes de rodar os testes e escreva o que encontrar. Para cada problema, anote a evidência, a consequência, a gravidade e a correção.
2. Olhe quatro áreas: segurança, desempenho, testes e contrato. Só depois disso compare as suas notas com os nomes dos testes fixos.
3. Leia as configurações `INVENTORY_ADMIN_KEY`, `INVENTORY_ALLOWED_ORIGINS` e `INVENTORY_DATABASE_URL` do parâmetro `environment`. Sem uma chave de pelo menos 32 caracteres, lance `RuntimeError`.
4. Corrija a busca, os limites, a validação, a resposta para um duplicado e o erro inesperado.
5. Deixe fora dos logs os headers e a query de cada requisição.
6. Crie `/ready`, que confere o banco, e mantenha `/health` independente dele. Crie as tabelas no lifespan.
7. Faça o fornecedor lento parar de bloquear as outras requisições.
8. Termine a revisão com a decisão: aprovado, aprovado com condições ou recusado, e o que ainda precisa ser conferido em um ambiente real.

## Resultados esperados

Antes do trabalho, os testes fixos terminam com este resumo:

```text
11 failed
```

Nenhum teste passa no começo, embora todas as rotas respondam. Um serviço que funciona não é o mesmo que um serviço pronto.

Quando o projeto estiver pronto, todos passam. A solução de referência termina com este resumo:

```text
11 passed
```

## Validação

Rode os testes fixos do seu trabalho na pasta do repositório, depois de cada passo:

```bash
python -m pytest -q projects/production-readiness-review/start
```

Os testes conferem as correções, não a sua revisão. Avalie a revisão com a rubrica ou com outra pessoa.

Olhe `projects/production-readiness-review/solution` só depois de terminar. É uma resposta possível, não a única. Para rodar os testes dela:

```bash
python -m pytest -q projects/production-readiness-review/solution
```

## Rubrica

Avalie o seu próprio trabalho. Dê os pontos completos só quando puder mostrar a evidência. A partir de 80 pontos, com todos os testes fixos passando, o projeto está pronto.

| Critério | Pontos |
|---|---:|
| Todos os testes fixos passam, sem mudanças nos arquivos fixos | 40 |
| A revisão tem evidências e uma ordem por risco, não só uma lista de opiniões | 15 |
| Cada correção resolve a causa, e foi escolhida a menor mudança | 15 |
| Os limites da revisão são claros: o que não foi verificado e como verificar | 15 |
| A decisão decorre das evidências | 15 |

## Segurança

A aplicação em `start` tem erros de propósito. Nunca a publique e nunca copie partes dela. A chave dela é fictícia.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Versioned Public Contract](../versioned-public-contract/README.pt-BR.md)
