# Documentação interativa: Swagger UI e ReDoc

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explorar as páginas /docs e /redoc geradas e enviar uma requisição a partir delas

## Pré-requisitos

[Sua primeira aplicação FastAPI](../first-application/README.pt-BR.md), um navegador e conexão com a internet para as duas páginas de documentação.

## Conceitos

O FastAPI lê suas rotas e seus tipos e produz um documento OpenAPI, uma descrição da API em JSON, em /openapi.json. Você não o escreve à mão.

Duas páginas usam esse documento. O Swagger UI, em /docs, lista as operações e consegue enviar requisições de verdade. O ReDoc, em /redoc, é uma página para leitura.

As páginas vêm do seu servidor, mas, por padrão, o navegador carrega os scripts e estilos delas de redes públicas de conteúdo. Sem internet elas ficam em branco, enquanto /openapi.json continua funcionando.

## Exemplos

Execute a solução do M00:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/solution --host 127.0.0.1 --port 8000
```

Abra http://127.0.0.1:8000/docs no navegador. Expanda GET /health, escolha Try it out e depois Execute. Em seguida, abra http://127.0.0.1:8000/redoc e encontre a mesma operação.

Você também pode conferir os três endereços em um segundo terminal (curl.exe no Windows):

```bash
curl -I http://127.0.0.1:8000/docs
curl -I http://127.0.0.1:8000/redoc
curl http://127.0.0.1:8000/openapi.json
```

## Resultados esperados

O Swagger UI mostra o título Inventory Service, versão 0.0.1, e depois do Execute mostra o código 200 e o corpo do health check. No terminal, /docs e /redoc respondem 200 com text/html, e o documento OpenAPI começa assim, abreviado aqui:

```text
{"openapi":"3.1.0","info":{"title":"Inventory Service","version":"0.0.1"},"paths":{"/health":{"get":{...}}}}
```

## Erros comuns

Página /docs em branco: o navegador não conseguiu carregar os arquivos externos, então confira a conexão ou algum bloqueador. Falta uma rota na página: o servidor está com o código antigo, então reinicie-o e recarregue a página. Tratar o Try it out como simulação: ele envia uma requisição de verdade ao seu servidor.

## Segurança

O Execute executa mesmo a operação, então mais adiante, com escrita, ele vai alterar dados. As páginas também descrevem sua API para quem conseguir abri-las; aqui, só o seu computador consegue.

## Atividade guiada

Pare a solução com Ctrl+C e execute a sua própria aplicação, da pasta start, com a rota health da lição anterior:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/start --host 127.0.0.1 --port 8000
```

Adicione uma docstring à função health no main.py da pasta start, reinicie este servidor e recarregue /docs. Onde o texto aparece? Depois encontre-o em /openapi.json.

## Resumo

O FastAPI gera o OpenAPI a partir do seu código; /docs permite testar a API, /redoc permite lê-la, e as duas páginas dependem de /openapi.json.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Sua primeira aplicação FastAPI](../first-application/README.pt-BR.md) · [Próxima: Estrutura do projeto e o Inventory Service](../project-layout/README.pt-BR.md)
