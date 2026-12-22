# Migrations & Data Evolution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Evoluir o schema com migrations do Alembic e um preenchimento de dados seguro

## Pré-requisitos

[Evoluindo dados com segurança](../../modules/m05/data-evolution/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório. Nível recomendado: Pleno.

## Cenário

Cada produto guarda o nome do fornecedor como texto, então o mesmo fornecedor aparece escrito de formas diferentes. A loja quer uma tabela de fornecedores. O serviço não pode parar, e nenhum dado pode se perder.

## Instruções

Trabalhe na pasta `projects/migrations-data-evolution/start`. O arquivo `test_project.py` é fixo: não o mude.

1. Leia `start/models.py` e a migration 0001. Não mude essa migration: ela já rodou.
2. Escreva a migration 0002, que expande: crie `supplier` com nome único, acrescente o `supplier_id` opcional em `product` e preencha os dois a partir de `supplier_name`. Tire os espaços em volta dos nomes e deixe nomes vazios sem fornecedor. Enquanto as duas colunas existem, o texto é a fonte da verdade: a versão nova do serviço grava as duas.
3. Escreva a migration 0003, que contrai: ligue de novo cada produto a partir do texto, porque a versão anterior do serviço pode ter criado e mudado linhas nesse meio-tempo, e depois remova `supplier_name`.
4. Escreva o downgrade das duas, que devolve o texto.
5. Atualize os modelos, para que o Alembic não encontre diferença entre eles e as migrations.

## Resultados esperados

Antes do trabalho, os testes fixos terminam com este resumo:

```text
8 failed
```

Todos os testes falham no começo, porque a revisão 0002 não existe e faltam as tabelas novas.

Quando o projeto estiver pronto, todos passam. A solução de referência termina com este resumo:

```text
8 passed
```

## Validação

Rode os testes fixos do seu trabalho na pasta do repositório, depois de cada passo:

```bash
python -m pytest -q projects/migrations-data-evolution/start
```

Rode também as migrations uma por uma em um banco de prática e olhe as linhas entre elas.

Olhe `projects/migrations-data-evolution/solution` só depois de terminar. É uma resposta possível, não a única. Para rodar os testes dela:

```bash
python -m pytest -q projects/migrations-data-evolution/solution
```

## Rubrica

Avalie o seu próprio trabalho. Dê os pontos completos só quando puder mostrar a evidência. A partir de 80 pontos, com todos os testes fixos passando, o projeto está pronto.

| Critério | Pontos |
|---|---:|
| Todos os testes fixos passam, sem mudanças nos arquivos fixos | 40 |
| Cada migration pode rodar enquanto a versão anterior do serviço ainda funciona | 15 |
| Repetir a cópia não criaria duplicatas | 15 |
| O downgrade foi testado com dados, e os seus limites são conhecidos | 15 |
| As constraints têm nome, e o banco mantém a relação válida | 15 |

## Segurança

As migrations deste projeto rodam só em arquivos SQLite feitos para a prática. Antes de mudar dados reais, faça um backup e teste como restaurá-lo.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Authenticated Inventory](../authenticated-inventory/README.pt-BR.md) · [Próximo: Tested Service Layer](../tested-service-layer/README.pt-BR.md)
