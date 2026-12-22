# Inventory CRUD API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir os endpoints CRUD do Inventory Service com regras de negócio, testes fixos e rubrica

## Pré-requisitos

[Atualizações parciais com PATCH](../../modules/m02/partial-updates/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório. Nível recomendado: Júnior.

## Cenário

A loja fictícia controla os produtos no papel. Ela precisa de uma API para cadastrar produtos, registrar o que entra e sai e ver o que está acabando. Neste projeto, tudo fica em memória.

## Instruções

Trabalhe na pasta `projects/inventory-crud-api/start`. O arquivo `test_project.py` é fixo: não o mude.

1. Abra `start/main.py`. Ele tem um dicionário chamado `products` e a rota de saúde. Mantenha os dois.
2. Crie `POST /products` com `sku`, `name` e `min_quantity`. Um produto novo começa com quantidade 0. Responda 201 com o header `Location` e 409 quando o SKU já existir.
3. Crie `GET /products/{sku}` e `GET /products`, em ordem de SKU, com `limit`, `offset` e o filtro `low_stock`, que mostra os produtos abaixo do mínimo.
4. Crie `PATCH /products/{sku}` para o nome e o mínimo. Ele muda só os campos enviados e recusa null.
5. Crie `POST /products/{sku}/movements` com `change`: positivo para entrada, negativo para saída. O estoque nunca fica abaixo de zero: responda 409. Uma mudança igual a zero é um dado inválido.
6. Crie `DELETE /products/{sku}`. Só um produto sem estoque pode ser apagado.

## Resultados esperados

Antes do trabalho, os testes fixos terminam com este resumo:

```text
12 failed, 1 passed
```

Um teste já passa, porque um endereço desconhecido também responde 404. Ele não prova que a sua rota está certa.

Quando o projeto estiver pronto, todos passam. A solução de referência termina com este resumo:

```text
13 passed
```

## Validação

Rode os testes fixos do seu trabalho na pasta do repositório, depois de cada passo:

```bash
python -m pytest -q projects/inventory-crud-api/start
```

Abra também o `/docs`, crie um produto por lá e leia as respostas como um cliente leria.

Olhe `projects/inventory-crud-api/solution` só depois de terminar. É uma resposta possível, não a única. Para rodar os testes dela:

```bash
python -m pytest -q projects/inventory-crud-api/solution
```

## Rubrica

Avalie o seu próprio trabalho. Dê os pontos completos só quando puder mostrar a evidência. A partir de 80 pontos, com todos os testes fixos passando, o projeto está pronto.

| Critério | Pontos |
|---|---:|
| Todos os testes fixos passam, sem mudanças nos arquivos fixos | 40 |
| Cada erro tem o status certo: 404, 409 ou 422 | 15 |
| Os modelos de entrada e de resposta são separados, e a quantidade só muda por movimentos | 15 |
| As regras ficam em um só lugar, sem código repetido | 15 |
| Os nomes e as mensagens são claros para outra pessoa | 15 |

## Segurança

A API não tem login, então execute-a só em 127.0.0.1. Use produtos fictícios.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Próximo: Validation & Error Contract](../validation-error-contract/README.pt-BR.md)
