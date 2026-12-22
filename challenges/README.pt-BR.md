# Desafios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Resolver 12 desafios práticos conferidos por testes fixos contra o Inventory Service

## Como trabalhar

Cada pasta tem `start.py`, onde você trabalha, e `solution.py`. O seu código estende a aplicação do Inventory Service, então os produtos e o formato de erro dele já estão lá. Trabalhe na raiz do repositório, com o ambiente da lição sobre o ambiente Python. O verificador carrega o seu arquivo, faz requisições fixas com `TestClient` e mostra o que está diferente. Os dados em memória recomeçam em cada cenário.

## O que é conferido

Os casos fixos em `challenges/catalog.json` comparam o status, os headers citados nos requisitos e o corpo JSON. Nos erros, eles comparam o status e o formato `application/problem+json`; o texto do erro é escolha sua. Há mais de uma solução certa.

## 1. Relatório de estoque baixo

Junior · Dificuldade: Fundamental · Lição: [Parâmetros de query, valores padrão e opcionais](../modules/m01/query-parameters/README.pt-BR.md)

A loja quer saber quais produtos estão para acabar.

Requisitos:

- `GET /reports/low-stock` devolve uma lista de objetos só com `sku` e `quantity`.
- O query parameter opcional `maximum`, de 0 a 100, é a maior quantidade do relatório. O padrão é 20.
- A menor quantidade vem primeiro. Com a mesma quantidade, use a ordem do SKU.

Confira a sua solução:

```bash
python -m scripts.challenge low-stock-report
```

[start.py](low-stock-report/start.py) · [Compare com uma solução](low-stock-report/solution.py)

## 2. Produtos de uma categoria

Junior · Dificuldade: Fundamental · Lição: [Lançando HTTPException](../modules/m04/http-exception/README.pt-BR.md)

Uma página da loja mostra uma categoria por vez.

Requisitos:

- `GET /categories/{category}/products` devolve `category`, `total` e `skus`, uma lista em ordem alfabética.
- Uma categoria sem produtos é respondida com 404.
- Os nomes são comparados exatamente: `Tools` não é `tools`.

Confira a sua solução:

```bash
python -m scripts.challenge products-by-category
```

[start.py](products-by-category/start.py) · [Compare com uma solução](products-by-category/solution.py)

## 3. Cadastrar um fornecedor

Junior · Dificuldade: Intermediária · Lição: [Recebendo um corpo de requisição](../modules/m01/request-body-basics/README.pt-BR.md)

A loja precisa cadastrar os seus fornecedores. Guarde-os na memória.

Requisitos:

- `POST /suppliers` recebe `code`, com exatamente três letras maiúsculas, e `name`, com 1 a 80 caracteres. Outro campo é recusado com 422.
- A resposta é 201 com o fornecedor e o header `Location: /suppliers/{code}`.
- Um código que já existe é respondido com 409, e o fornecedor salvo não muda.
- `GET /suppliers/{code}` devolve o fornecedor, ou 404.

Confira a sua solução:

```bash
python -m scripts.challenge create-supplier
```

[start.py](create-supplier/start.py) · [Compare com uma solução](create-supplier/solution.py)

## 4. Lista de preços pública

Junior · Dificuldade: Intermediária · Lição: [Filtrando a saída com response_model](../modules/m02/response-model/README.pt-BR.md)

Os parceiros recebem os preços, mas não podem ver o estoque.

Requisitos:

- `GET /price-list` devolve objetos só com `sku` e `price`, na ordem do SKU.
- `price` é um texto em unidades, com duas casas decimais: 1290 centavos viram `"12.90"`.
- A resposta tem o header `Cache-Control: max-age=300`.

Confira a sua solução:

```bash
python -m scripts.challenge price-list
```

[start.py](price-list/start.py) · [Compare com uma solução](price-list/solution.py)

## 5. Catálogo com páginas

Mid-level · Dificuldade: Intermediária · Lição: [Paginação, filtros e ordenação](../modules/m04/pagination/README.pt-BR.md)

O catálogo vai crescer, então precisa de páginas e de um link para a próxima.

Requisitos:

- `GET /catalog` devolve `items`, os SKUs da página em ordem alfabética, e `total`, o número de todos os produtos.
- `offset` começa em 0, que é o padrão. `limit` vai de 1 a 5, e o padrão é 2.
- Quando há uma próxima página, o header `Link` tem a forma `</catalog?offset=2&limit=2>; rel="next"`. A última página não tem o header.

Confira a sua solução:

```bash
python -m scripts.challenge paginated-catalog
```

[start.py](paginated-catalog/start.py) · [Compare com uma solução](paginated-catalog/solution.py)

## 6. Leitura condicional

Mid-level · Dificuldade: Intermediária · Lição: [Respostas vazias e condicionais](../modules/m04/conditional-responses/README.pt-BR.md)

Os clientes leem o mesmo produto muitas vezes. Não envie de novo o que eles já têm.

Requisitos:

- `GET /catalog/{sku}` devolve o produto completo, ou 404.
- O header `ETag` é `"{sku}-{priceCents}-{quantity}"`, com as aspas duplas.
- Quando `If-None-Match` tem esse valor, a resposta é 304, sem corpo e com o mesmo `ETag`. O header também pode ter uma lista separada por vírgulas, o prefixo `W/`, ou `*`.

Confira a sua solução:

```bash
python -m scripts.challenge conditional-product
```

[start.py](conditional-product/start.py) · [Compare com uma solução](conditional-product/solution.py)

## 7. Mudança de estoque protegida

Mid-level · Dificuldade: Intermediária · Lição: [API keys e headers de segurança](../modules/m06/api-keys-and-security-headers/README.pt-BR.md)

Todos podem ler o estoque, mas só o sistema do depósito pode mudá-lo.

Requisitos:

- `GET /stock/{sku}` devolve `sku` e `quantity`, ou 404.
- `PUT /stock/{sku}` recebe `quantity`, zero ou mais, e devolve o estoque novo, ou 404.
- A mudança exige o header `X-API-Key` com o valor da variável de ambiente `INVENTORY_API_KEY`, que o verificador define. Sem a chave certa, a resposta é 401 com `WWW-Authenticate: APIKey`.
- A chave é conferida primeiro: um cliente sem ela não descobre se o produto existe ou se a quantidade é válida. A exceção é um corpo que não é JSON: o FastAPI lê o corpo antes das dependências e responde 422, e o verificador não testa esse caso.

Confira a sua solução:

```bash
python -m scripts.challenge protected-stock
```

[start.py](protected-stock/start.py) · [Compare com uma solução](protected-stock/solution.py)

## 8. Atualização parcial

Mid-level · Dificuldade: Intermediária · Lição: [Atualizações parciais com PATCH](../modules/m02/partial-updates/README.pt-BR.md)

Um editor muda o nome ou o preço de um produto sem enviar tudo.

Requisitos:

- `PATCH /drafts/{sku}` recebe `name`, não vazio, e `priceCents`, zero ou mais. Os dois são opcionais.
- Só mudam os campos que foram enviados. A resposta é o produto completo, ou 404.
- `null` e qualquer outro campo, como `quantity`, são recusados com 422, e nada muda.
- `GET /drafts/{sku}` devolve o produto atual. `GET /products/{sku}` não muda.

Confira a sua solução:

```bash
python -m scripts.challenge partial-update
```

[start.py](partial-update/start.py) · [Compare com uma solução](partial-update/solution.py)

## 9. Pedidos sem duplicação

Senior · Dificuldade: Avançada · Lição: [Transações, constraints e erros de integridade](../modules/m05/transactions-and-integrity/README.pt-BR.md)

Um cliente que não recebe resposta envia o pedido de novo. A segunda tentativa não pode tirar o estoque duas vezes.

Requisitos:

- `POST /orders` recebe `sku` e `quantity`, um ou mais, e exige o header `Idempotency-Key`. A resposta é 201 com `id`, `sku` e `quantity`. O primeiro `id` é 1.
- A mesma chave com o mesmo pedido devolve a primeira resposta de novo, com o header `Idempotent-Replayed: true`, e o estoque não muda.
- A mesma chave com outro pedido é respondida com 409. Um produto que não existe dá 404, e um pedido maior que o estoque dá 409.
- Um pedido recusado não usa a chave. `GET /stock/{sku}` devolve só o número de unidades.

Confira a sua solução:

```bash
python -m scripts.challenge idempotent-orders
```

[start.py](idempotent-orders/start.py) · [Compare com uma solução](idempotent-orders/solution.py)

## 10. Duas pessoas, um produto

Senior · Dificuldade: Avançada · Lição: [Transações, constraints e erros de integridade](../modules/m05/transactions-and-integrity/README.pt-BR.md)

Dois funcionários abrem o mesmo produto e salvam contagens diferentes. O segundo precisa saber que o estoque mudou.

Requisitos:

- `GET /stock/{sku}` devolve `quantity` e um `ETag` com a versão do produto. A primeira versão é `"1"`, com as aspas duplas.
- `PUT /stock/{sku}` recebe `quantity`, zero ou mais, e o header `If-Match` com a versão que foi lida. A resposta tem a nova `quantity` e o novo `ETag`.
- Sem `If-Match`, a resposta é 428. Com outra versão, é 412. Nos dois casos, nada muda.
- Cada produto tem a sua própria versão. Um produto desconhecido dá 404.

Confira a sua solução:

```bash
python -m scripts.challenge optimistic-locking
```

[start.py](optimistic-locking/start.py) · [Compare com uma solução](optimistic-locking/solution.py)

## 11. Aposentar uma operação antiga

Senior · Dificuldade: Intermediária · Lição: [Depreciação e sunset](../modules/m09/deprecation/README.pt-BR.md)

A versão 1 devolve o preço como um número decimal. Crie a versão 2 e anuncie o fim da primeira, sem quebrar os seus clientes.

Requisitos:

- `GET /v1/prices/{sku}` devolve `sku` e `price`, um número em unidades, como 12.9.
- `GET /v2/prices/{sku}` devolve `sku`, `priceCents` e `currency`, sempre `EUR`. Nas duas versões, um produto desconhecido dá 404.
- As respostas 200 da versão 1 têm `Deprecation: @1767225600` (1º de janeiro de 2026), `Sunset: Fri, 01 Jan 2027 00:00:00 GMT` e `Link: </v2/prices/{sku}>; rel="successor-version"`, com o SKU da requisição. A versão 2 não tem esses headers.
- No documento OpenAPI, só a versão 1 está marcada como `deprecated`.

Confira a sua solução:

```bash
python -m scripts.challenge deprecated-price
```

[start.py](deprecated-price/start.py) · [Compare com uma solução](deprecated-price/solution.py)

## 12. Webhook assinado

Senior · Dificuldade: Avançada · Lição: [Fundamentos de segurança para APIs](../modules/m06/security-fundamentals/README.pt-BR.md)

O sistema do depósito envia uma mensagem quando conta o estoque. Aceite só mensagens assinadas por ele.

Requisitos:

- `POST /webhooks/stock` recebe um corpo JSON com `sku` e `quantity`, zero ou mais, e muda o estoque. A resposta é 204, sem corpo.
- O header `X-Signature` é `sha256=` e o HMAC-SHA256 dos bytes exatos do corpo, em hexadecimal. A chave é a variável de ambiente `WEBHOOK_SECRET`, que o verificador define.
- Uma assinatura ausente ou errada dá 401 com `WWW-Authenticate: Signature`, mesmo quando o corpo não é válido.
- Com a assinatura certa, um corpo inválido dá 422 e um produto desconhecido dá 404. `GET /stock/{sku}` devolve só o número de unidades.

Confira a sua solução:

```bash
python -m scripts.challenge signed-webhook
```

[start.py](signed-webhook/start.py) · [Compare com uma solução](signed-webhook/solution.py)

## Navegação

[Guia](../docs/localized/README.pt-BR.md) · [Anterior: Quiz Senior](../quizzes/senior/README.pt-BR.md) · [Próxima: Perguntas de entrevista técnica](../interviews/questions/README.pt-BR.md)
