# Tested Service Layer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Cobrir a camada de serviço e os endpoints com TestClient, sobrescrita de dependências e um banco isolado

## Pré-requisitos

[Separando rotas, serviços e repositórios](../../modules/m03/service-layer/README.pt-BR.md), [Testando com um banco isolado](../../modules/m07/database-tests/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório. Nível recomendado: Pleno.

## Cenário

As reservas funcionam, mas ninguém tem coragem de mudá-las, porque não há testes. Desta vez, a aplicação está pronta e correta. O seu trabalho é escrever testes que perceberiam um erro.

## Instruções

Trabalhe na pasta `projects/tested-service-layer/start`. O arquivo `test_project.py` é fixo: não o mude.

1. Leia `start/service.py` e `start/main.py`. Não os mude.
2. Escreva os seus testes em `start/test_reservations.py`.
3. Dê a cada teste um banco isolado em memória, com produtos conhecidos.
4. Teste o serviço diretamente, com um notificador falso que guarda os avisos que recebe.
5. Teste as rotas com `TestClient` e `dependency_overrides`. Limpe as substituições no fim.
6. Procure os limites: a última unidade, uma unidade a mais, zero e o ponto exato em que o aviso começa.
7. Teste duas reservas ao mesmo tempo, sem threads: uma sessão lê o produto e o guarda em uma variável, outra sessão reserva, e então a primeira reserva.
8. Rode os testes fixos. Eles copiam a aplicação para uma pasta temporária, colocam um erro por vez e conferem se os seus testes falham.

## Resultados esperados

Antes do trabalho, os testes fixos terminam com este resumo:

```text
9 failed, 2 passed
```

Os dois testes que passam no começo só dizem que o teste de exemplo funciona. Os outros nove são erros que nenhum teste percebe ainda.

Quando o projeto estiver pronto, todos passam. A solução de referência termina com este resumo:

```text
22 passed
```

Os seus testes mudam esse número: os dez testes fixos precisam passar, mais os seus.

## Validação

Rode os testes fixos do seu trabalho na pasta do repositório, depois de cada passo:

```bash
python -m pytest -q projects/tested-service-layer/start
```

Coloque também um erro seu na aplicação, veja os seus testes falharem e desfaça a mudança.

Olhe `projects/tested-service-layer/solution` só depois de terminar. É uma resposta possível, não a única. Para rodar os testes dela:

```bash
python -m pytest -q projects/tested-service-layer/solution
```

## Rubrica

Avalie o seu próprio trabalho. Dê os pontos completos só quando puder mostrar a evidência. A partir de 80 pontos, com todos os testes fixos passando, o projeto está pronto.

| Critério | Pontos |
|---|---:|
| Todos os testes fixos passam, sem mudanças nos arquivos fixos | 40 |
| Cada teste tem um motivo para falhar, e o nome diz qual | 15 |
| Os testes não dependem de ordem, de tempo nem do banco real | 15 |
| O objeto falso substitui só o que é externo | 15 |
| Status, corpo e dados salvos são conferidos, não só o status | 15 |

## Segurança

As substituições e o banco em memória mantêm os testes longe de dados reais. Nunca aponte uma suíte de testes para um banco que alguém usa.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Migrations & Data Evolution](../migrations-data-evolution/README.pt-BR.md) · [Próximo: Versioned Public Contract](../versioned-public-contract/README.pt-BR.md)
