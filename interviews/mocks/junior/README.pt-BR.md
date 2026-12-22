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

### 1. Apresentação

- Explica a API com palavras simples, dentro do tempo
- Separa o próprio trabalho do trabalho dos outros

### 3. Revisão de código

- O corpo é um dict sem validação: um produto sem `sku` é salvo e depois causa um erro 500
- Um produto que não existe é respondido com 200 em vez de 404
- A criação responde 200, em vez de 201 com `Location`
- O mesmo SKU pode ser criado duas vezes, em vez de dar 409
- A resposta mostra o custo do produto; um modelo de saída o esconderia

### 4. Projeto

- Usa substantivos nos endereços e os métodos certos
- Dá o status do sucesso e de pelo menos dois erros
- Define quais campos são obrigatórios e os seus limites

### 5. As suas perguntas

- Faz perguntas que mostram interesse em como a equipe trabalha

## Avaliação

Some os pontos e escreva uma coisa que foi bem e uma para praticar. Com menos da metade dos pontos, estude as lições da parte mais fraca. Entre a metade e 80%, repita a entrevista em alguns dias, com outra pessoa. Acima de 80%, tente o próximo nível ou um tema novo. O máximo aqui é de 40 pontos. Quem dá os pontos são pessoas: nenhum programa e nenhuma IA avalia a entrevista, e o total não prevê o resultado de uma real.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Perguntas de entrevista técnica](../../questions/README.pt-BR.md) · [Próxima: Simulado de entrevista Mid-level](../mid/README.pt-BR.md)
