# Validation & Error Contract

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar validação rigorosa e um contrato de erro consistente em todo o Inventory Service

## Pré-requisitos

[Um contrato de erro consistente](../../modules/m04/error-contract/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório. Nível recomendado: Júnior.

## Cenário

Duas equipes usam a API e reclamam da mesma coisa: cada erro tem um formato diferente, e dados errados são aceitos. Você vai definir o que é válido e dar um só formato a todos os erros.

## Instruções

Trabalhe na pasta `projects/validation-error-contract/start`. O arquivo `test_project.py` é fixo: não o mude.

1. Abra `start/main.py`. As rotas funcionam, mas aceitam quase tudo.
2. Deixe o modelo do produto novo rigoroso: SKU com três letras, um hífen e três números; nome de 1 a 80 caracteres, sem espaços em volta; quantidade como inteiro de verdade, de 0 a 100000; nenhum campo desconhecido.
3. Responda todos os erros como `application/problem+json`, com exatamente estes campos: `type`, `title`, `status`, `detail`, `code` e `errors`.
4. Use os códigos `invalid_data`, `product_not_found`, `duplicate_sku` e `unexpected_error`. Nos erros do framework, use o nome do status, como `method_not_allowed`.
5. Em dados inválidos, `errors` lista o `field`, como `body.sku`, e o `code` dado pelo Pydantic. Nunca repita o valor recusado.
6. Mantenha a rota `/reports/stock-value` como está. Ela falha de propósito, e o cliente não pode ver o motivo.
7. Documente os erros de cada rota no OpenAPI com um só modelo e o media type `application/problem+json`.

## Resultados esperados

Antes do trabalho, os testes fixos terminam com este resumo:

```text
11 failed, 1 passed
```

O teste que passa no começo protege o produto válido. Ele precisa continuar passando enquanto você deixa as regras mais rigorosas.

Quando o projeto estiver pronto, todos passam. A solução de referência termina com este resumo:

```text
12 passed
```

## Validação

Rode os testes fixos do seu trabalho na pasta do repositório, depois de cada passo:

```bash
python -m pytest -q projects/validation-error-contract/start
```

Envie também um JSON quebrado à mão e leia a resposta: ela precisa ter o mesmo formato.

Olhe `projects/validation-error-contract/solution` só depois de terminar. É uma resposta possível, não a única. Para rodar os testes dela:

```bash
python -m pytest -q projects/validation-error-contract/solution
```

## Rubrica

Avalie o seu próprio trabalho. Dê os pontos completos só quando puder mostrar a evidência. A partir de 80 pontos, com todos os testes fixos passando, o projeto está pronto.

| Critério | Pontos |
|---|---:|
| Todos os testes fixos passam, sem mudanças nos arquivos fixos | 40 |
| Um cliente consegue decidir pelo `code`, sem ler o texto | 15 |
| Nenhuma resposta mostra detalhes internos nem o valor recusado | 15 |
| O formato do erro é montado em uma só função | 15 |
| Os erros de negócio não dependem de código HTTP dentro das rotas | 15 |

## Segurança

Respostas de erro e logs podem levar dados privados. Envie só valores fictícios e olhe o que os seus handlers escrevem.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Inventory CRUD API](../inventory-crud-api/README.pt-BR.md) · [Próximo: Persistent Catalog with SQLite](../persistent-catalog-sqlite/README.pt-BR.md)
