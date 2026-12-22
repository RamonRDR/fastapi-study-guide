# Persistent Catalog with SQLite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Persistir o catálogo no SQLite com SQLAlchemy 2.x sem mudar o contrato da API

## Pré-requisitos

[De objetos ORM a modelos de resposta](../../modules/m05/orm-to-response-models/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório. Nível recomendado: Júnior.

## Cenário

O catálogo funciona, mas um reinício perde tudo. Clientes já o usam, então as respostas não podem mudar: só muda o lugar onde os dados ficam.

## Instruções

Trabalhe na pasta `projects/persistent-catalog-sqlite/start`. O arquivo `test_project.py` é fixo: não o mude.

1. Abra `start/main.py`. Os testes chamam `create_app(database_url)`, então mantenha essa função e o seu parâmetro.
2. Crie os modelos do SQLAlchemy para as tabelas `product` e `tag`. Um produto tem várias tags, e a ordem delas não muda.
3. Crie as tabelas no lifespan e dê a cada requisição a sua própria sessão, por uma dependência.
4. Mude cada rota para usar o banco. Mantenha os mesmos status, campos e mensagens.
5. Deixe o banco proteger os dados: um SKU único e uma quantidade que nunca é negativa.
6. Registre um movimento com um `UPDATE` que calcula no banco, para que duas requisições ao mesmo tempo não percam estoque.

## Resultados esperados

Antes do trabalho, os testes fixos terminam com este resumo:

```text
2 failed, 5 passed
```

Cinco testes passam no começo, porque descrevem o contrato que não pode mudar. Os dois que falham tratam de dados que sobrevivem e de regras no banco.

Quando o projeto estiver pronto, todos passam. A solução de referência termina com este resumo:

```text
7 passed
```

## Validação

Rode os testes fixos do seu trabalho na pasta do repositório, depois de cada passo:

```bash
python -m pytest -q projects/persistent-catalog-sqlite/start
```

Inicie também a aplicação, crie um produto, reinicie-a e leia o produto de novo.

Olhe `projects/persistent-catalog-sqlite/solution` só depois de terminar. É uma resposta possível, não a única. Para rodar os testes dela:

```bash
python -m pytest -q projects/persistent-catalog-sqlite/solution
```

## Rubrica

Avalie o seu próprio trabalho. Dê os pontos completos só quando puder mostrar a evidência. A partir de 80 pontos, com todos os testes fixos passando, o projeto está pronto.

| Critério | Pontos |
|---|---:|
| Todos os testes fixos passam, sem mudanças nos arquivos fixos | 40 |
| Os modelos do banco e do contrato são separados | 15 |
| O banco recusa dados inválidos mesmo sem a aplicação | 15 |
| Cada sessão é fechada, e um erro desfaz a transação | 15 |
| A lista lê as tags sem uma consulta por produto | 15 |

## Segurança

O arquivo `inventory-project.db` é um banco de prática, ignorado pelo Git. Apague-o quando quiser recomeçar.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Validation & Error Contract](../validation-error-contract/README.pt-BR.md) · [Próximo: Authenticated Inventory](../authenticated-inventory/README.pt-BR.md)
