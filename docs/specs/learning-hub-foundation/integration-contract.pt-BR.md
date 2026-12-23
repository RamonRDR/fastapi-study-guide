# Contrato de integração com o Learning Hub 1.0.0

[English](integration-contract.md) · [Português](integration-contract.pt-BR.md) · [Español](integration-contract.es.md)

Status: integrado. O registry do Learning Hub lista este guia com um lock na v1.0.0 (PR 21 daquele repositório), e o README vincula os outros guias e o [registro de guias relacionados](related-guides.pt-BR.md). O site não muda.

## 1. O que o guia entrega

Um commit deste repositório público, identificado pelo seu ID SHA-1 completo, de 40 caracteres, e pela sua tree. Os dados estão em `curriculum/manifest.json` (IDs, ordem, títulos, objetivos, pré-requisitos, senioridade e os três caminhos localizados de cada entrada), `reference/catalog.json` (100 entradas em 12 categorias), `quizzes/bank.json` (36 questões), `challenges/catalog.json` (12), `interviews/questions/bank.json` (24) e `interviews/mocks/catalog.json` (3). O arquivo `tests/fixtures/inventory-service/contract-cases.json` tem a versão e os casos fixos do Inventory Service. O caminho de cada página vem do manifesto, e a navegação segue a ordem dele. Um consumidor usa o ID do guia, o tipo e o ID estável como chave, e nunca monta um ID a partir de um título ou de um caminho.

## 2. O lock de revisão

Um lock é um JSON estrito em UTF-8 que obedece a `schemas/revision-lock.schema.json`: `lockVersion` 1.0.0, `guideId` fastapi-study-guide, `revision` e `tree` com IDs completos em minúsculas, `versions` com `manifest` 0.1.0 e `inventoryService` 0.1.0, e `blobs` com exatamente os IDs de blob do Git dos sete arquivos acima e de `schemas/curriculum-manifest.schema.json`. Chaves duplicadas, campos sobrando ou faltando, outras versões e revisões curtas ou simbólicas são rejeitados. Um lock só é confiável quando o mantenedor aprovou a sua revisão exata: um lock consistente de origem desconhecida não é uma autorização.

## 3. Como um snapshot é aceito

O consumidor roda a partir de ferramentas confiáveis, nunca do snapshot. Ele lê objetos do Git por ID completo em um repositório local, com objetos de substituição, buscas tardias e protocolos de rede desligados. A revisão precisa ser um commit com a tree travada. Cada entrada precisa ser um arquivo regular (modo 100644) em um caminho seguro, sem colisões de maiúsculas e minúsculas. Os limites são 1.024 arquivos, 16 MiB no total, 2 MiB por arquivo, 200 caracteres por caminho, 4.096 bytes por entrada da listagem, e tempo; o Git para assim que um limite é passado. Os arquivos travados precisam ser iguais. Um lock com aninhamento demais, um repositório sem todos os arquivos da tree, ou um snapshot que não pode ser gravado na pasta temporária, é recusado da mesma forma.

Depois, cada arquivo é gravado em uma pasta privada nova, após a conferência do seu hash, e a pasta precisa ter exatamente os arquivos da tree. As verificações confiáveis rodam nesses bytes: o schema precisa ser igual ao das ferramentas, as versões e o ID do guia precisam corresponder ao lock, o guia precisa estar todo publicado, e as verificações de currículo, referência, avaliação e entrevistas precisam passar, com as páginas geradas iguais aos seus catálogos. A pasta é removida antes do fim do comando, e o repositório não muda. Nada do snapshot é importado ou executado.

## 4. Entrega

Rode a partir de uma cópia confiável deste guia:

```bash
python -m scripts.learning_hub_consumer --repository PATH --lock PATH
```

O código de saída 0 mostra uma linha PASS com a revisão, os arquivos, os bytes, as entradas e um resumo do inventário. O código de saída 1 mostra um motivo curto. O lock de referência serve só para testes e CI. Um consumidor futuro mantém o seu último lock aceito e só muda para um novo depois que ele passa; a função `choose`, no mesmo módulo, mostra a regra. O commit e a tag da release são registrados depois da sua própria aprovação.

Fora do escopo, cada um com aprovação separada: entradas e adaptadores no registro, o site, o progresso de quem estuda, a verificação de assinaturas e qualquer download pela rede.
