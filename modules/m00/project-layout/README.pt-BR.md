# Estrutura do projeto e o Inventory Service

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Navegar pelas pastas de ponto de partida e de solução de referência do Inventory Service

## Pré-requisitos

[Documentação interativa: Swagger UI e ReDoc](../interactive-docs/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

O Inventory Service é o projeto que cresce junto com este guia: uma API para um depósito fictício. A pasta dele tem dois tipos de código.

A pasta app guarda o serviço atual, com os dados na pasta data. A pasta steps guarda a prática de cada módulo: start é onde você escreve, e solution é a referência para comparar. Cada módulo com prática ganha seu próprio par de pastas.

Trabalhe em start, tente por conta própria e só abra solution depois da sua tentativa. Se quiser recomeçar do zero, o Git consegue restaurar o arquivo original.

## Exemplos

As partes que importam agora:

```text
inventory-service/
  app/main.py
  data/inventory.json
  steps/
    m00/
      start/main.py
      solution/main.py
      solution/asgi_hello.py
      solution/buggy.py
      solution/call_service.py
```

Execute o serviço atual, que tem sua própria linha de comando e sempre escuta em 127.0.0.1:

```bash
python inventory-service/app/main.py --port 8000
```

Confira em um segundo terminal (curl.exe no Windows):

```bash
curl http://127.0.0.1:8000/health
```

## Resultados esperados

A resposta é `{"status":"ok","serviceVersion":"0.1.0"}`. Ela tem um campo a mais que a sua aplicação do M00, porque o serviço em app está à frente do exercício do M00.

## Erros comuns

No such file or directory: o terminal não está na pasta do repositório, então volte para a pasta que contém inventory-service. Confundir as aplicações: existe um main.py em app, em start e em solution, então confira qual deles o seu comando indica. Editar solution sem querer: use git status para ver o que mudou.

## Segurança

Todos os produtos e nomes do conjunto de dados são fictícios. Nunca coloque dados reais de clientes ou senhas em um projeto de prática, porque eles podem acabar em um repositório público.

## Atividade guiada

Abra os três arquivos main.py e liste uma coisa que app tem e solution não tem. Depois mude uma linha em start, rode git status e git diff e use git restore com o caminho do arquivo para desfazer. Restaure só o que você não quer guardar.

## Resumo

A pasta app é o serviço, start é o seu espaço de trabalho e solution é a referência de cada módulo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Documentação interativa: Swagger UI e ReDoc](../interactive-docs/README.pt-BR.md) · [Próxima: Recarga automática, logs e depuração](../reload-and-debugging/README.pt-BR.md)
