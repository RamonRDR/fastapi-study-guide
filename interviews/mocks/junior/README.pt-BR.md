# Simulado de entrevista Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer um simulado de entrevista Junior de 30 minutos e se autoavaliar com a rubrica

## Como fazer a entrevista

Uma pessoa entrevista e a outra é candidata. Quem entrevista abre esta página e compartilha só a tarefa e o código de cada parte, nunca a seção para quem entrevista. Use um relógio e pare cada parte no seu tempo, mesmo que não esteja completa. Se praticar sem outra pessoa, grave a si mesmo e leia a última seção só no fim.

## Cronograma

| Parte | Minutos | Pontos |
| --- | --- | --- |
| Apresentação | 3 | 4 |
| Perguntas técnicas | 10 | 18 |
| Revisão de código | 10 | 10 |
| Projeto | 5 | 6 |
| As suas perguntas | 2 | 2 |
| Total | 30 | 40 |

## 1. Apresentação

Apresente-se e apresente uma API que você construiu, nos estudos ou no trabalho. Diga o que ela faz, qual foi a sua parte e o que você aprendeu.

## 2. Perguntas técnicas

Faça uma pergunta por vez. Use a pergunta de continuação quando sobrar tempo. As respostas de exemplo e os critérios estão na página de perguntas técnicas.

- 2. Como o FastAPI decide se um parâmetro vem do caminho, da query string ou do corpo?
- 3. Quando uma API responde 404, 409 e 422? Dê um exemplo de cada um.
- 6. O que é uma dependência no FastAPI, e por que não simplesmente chamar a função dentro da rota?

[Perguntas de entrevista técnica](../../questions/README.pt-BR.md)

## 3. Revisão de código

Leia este código em voz alta e diga o que você mudaria, começando pelo problema mais importante. Os imports ficaram de fora.

```python
products = [{"sku": "CBL-001", "name": "Cable", "cost_cents": 700}]


@app.post("/products")
def create_product(product: dict):
    products.append(product)
    return product


@app.get("/products/{sku}")
def read_product(sku: str):
    for product in products:
        if product["sku"] == sku:
            return product
    return {"error": "not found"}
```

## 4. Projeto

A loja quer cadastrar os fornecedores de cada produto. Diga quais operações você criaria, com o endereço, o método, o corpo e o status de cada resposta.

## 5. As suas perguntas

Prepare duas perguntas sobre a equipe, os testes, a publicação de mudanças ou os primeiros meses de trabalho.

## Para quem entrevista: critérios

Dê a cada critério 0 ponto quando ele não apareceu, 1 quando apareceu com ajuda ou sem um motivo, e 2 quando a pessoa candidata o explicou sem ajuda. Nas perguntas técnicas, use os três critérios de cada uma, na página indicada.

Cada resposta de exemplo é uma boa resposta, não a única. Dê os pontos pelos critérios, e aceite outra solução com um bom motivo. As histórias e os números são exemplos: a pessoa candidata conta os seus.

### 1. Apresentação

- Explica a API com palavras simples, dentro do tempo
- Separa o próprio trabalho do trabalho dos outros

**Resposta de exemplo:**

- Estudo desenvolvimento back-end. Meu projeto principal é uma pequena API, em FastAPI, que controla o estoque de uma loja: ela lista os produtos, cadastra novos e altera as quantidades.
- Fiz com outra pessoa do curso. Ela criou as tabelas, e eu escrevi as operações, a validação da entrada e os testes.
- Aprendi a testar também os erros. Minha primeira versão aceitava uma quantidade negativa, e um teste mostrou isso. Agora o modelo a recusa com 422.

### 3. Revisão de código

- O corpo é um dict sem validação: um produto sem `sku` é salvo e depois causa um erro 500
- Um produto que não existe é respondido com 200 em vez de 404
- A criação responde 200, em vez de 201 com `Location`
- O mesmo SKU pode ser criado duas vezes, em vez de dar 409
- A resposta mostra o custo do produto; um modelo de saída o esconderia

**Resposta de exemplo:**

- O problema mais importante é a entrada: `product: dict` aceita qualquer objeto JSON. Um produto sem `sku` é salvo, e depois `product["sku"]` gera `KeyError`, então a leitura de outros produtos responde 500. Eu criaria um modelo `ProductIn` com os campos obrigatórios, os limites deles e `extra="forbid"`.
- Depois, a resposta mostra `cost_cents`, que é interno. Eu usaria um modelo de saída sem o custo, `ProductOut`, como tipo de retorno das duas operações.
- Um produto que não existe é respondido com 200 e um erro no corpo, então o cliente pensa que deu certo. Eu usaria `raise HTTPException(404, "Product not found.")`.
- Na criação, eu responderia 201 com `Location: /products/{sku}`, e 409 quando o SKU já existe. Hoje o segundo produto com o mesmo SKU é salvo, mas ninguém consegue lê-lo.
- Por último, a lista fica na memória do processo: os produtos somem quando ele reinicia. Isso basta para um exercício; uma API real precisa de um banco de dados, com uma restrição de unicidade no SKU.

### 4. Projeto

- Usa substantivos nos endereços e os métodos certos
- Dá o status do sucesso e de pelo menos dois erros
- Define quais campos são obrigatórios e os seus limites

**Resposta de exemplo:**

- Suponho que um fornecedor pode vender muitos produtos e um produto pode ter muitos fornecedores. Por isso eu cadastraria o fornecedor uma vez e depois o vincularia a cada produto.
- `POST /suppliers` com `{"code": "ACM", "name": "Acme Cables"}` responde 201 com `Location: /suppliers/ACM`. Os dois campos são obrigatórios: o código tem três letras maiúsculas e o nome tem de 1 a 80 caracteres. Um corpo inválido recebe 422 e um código repetido recebe 409.
- `GET /products/{sku}/suppliers` responde 200 com a lista, que pode estar vazia, e 404 quando o produto não existe.
- `PUT /products/{sku}/suppliers/{code}` cria o vínculo, sem corpo, e responde 204. Escolhi PUT porque o cliente conhece o endereço e pode repetir a requisição sem criar um segundo vínculo. Um produto ou um fornecedor que não existe recebe 404.
- `DELETE /products/{sku}/suppliers/{code}` remove só o vínculo e responde 204, ou 404 quando não há vínculo. O fornecedor continua cadastrado.

### 5. As suas perguntas

- Faz perguntas que mostram interesse em como a equipe trabalha

**Resposta de exemplo:**

- Como seria um bom primeiro mês para a pessoa nesta vaga, e quem revisaria o meu código?
- Quais testes rodam antes de uma mudança chegar à produção, e o que vocês fazem quando um deles falha?
- Essas perguntas são boas porque as respostas mostram como o time trabalha, e não estão no site da empresa.

## Avaliação

Some os pontos e escreva uma coisa que foi bem e uma para praticar. Com menos da metade dos pontos, estude as lições da parte mais fraca. Entre a metade e 80%, repita a entrevista em alguns dias, com outra pessoa. Acima de 80%, tente o próximo nível ou um tema novo. O máximo aqui é de 40 pontos. Quem dá os pontos são pessoas: nenhum programa e nenhuma IA avalia a entrevista, e o total não prevê o resultado de uma real.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Perguntas de entrevista técnica](../../questions/README.pt-BR.md) · [Próxima: Simulado de entrevista Mid-level](../mid/README.pt-BR.md)
