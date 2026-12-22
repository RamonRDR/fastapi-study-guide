# Simulado de entrevista Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer um simulado de entrevista Mid-level de 45 minutos e se autoavaliar com a rubrica

## Como fazer a entrevista

Uma pessoa entrevista e a outra é candidata. Quem entrevista abre esta página e compartilha só a tarefa e o código de cada parte, nunca a seção para quem entrevista. Use um relógio e pare cada parte no seu tempo, mesmo que não esteja completa. Se praticar sem outra pessoa, grave a si mesmo e leia a última seção só no fim.

## Cronograma

| Parte | Minutos | Pontos |
| --- | --- | --- |
| Apresentação | 3 | 4 |
| Perguntas técnicas | 12 | 18 |
| Revisão de código | 12 | 10 |
| Projeto | 14 | 8 |
| As suas perguntas | 4 | 2 |
| Total | 45 | 42 |

## 1. Apresentação

Apresente-se e descreva uma decisão técnica que você tomou em uma API. Diga quais opções tinha e qual foi o resultado.

## 2. Perguntas técnicas

Faça uma pergunta por vez. Use a pergunta de continuação quando sobrar tempo. As respostas de exemplo e os critérios estão na página de perguntas técnicas.

- 9. Quando você escreve uma rota com async def, e quando com def?
- 12. Descreva o caminho de um login com JWT, da senha até uma rota protegida.
- 13. Como você testa uma API que usa um banco de dados e autenticação?

[Perguntas de entrevista técnica](../../questions/README.pt-BR.md)

## 3. Revisão de código

Este código está em um pull request. Diga o que precisa mudar antes do merge e o que pode esperar. `engine` é um engine do SQLAlchemy, e os imports ficaram de fora.

```python
session = Session(engine)


@app.get("/products")
async def list_products(q: str = ""):
    rows = session.execute(text(f"SELECT sku, name FROM product WHERE name LIKE '%{q}%'"))
    return [dict(row._mapping) for row in rows]


@app.delete("/products/{sku}")
def delete_product(sku: str, authorization: Annotated[str, Header()]):
    jwt.decode(authorization.removeprefix("Bearer "), options={"verify_signature": False})
    session.execute(text("DELETE FROM product WHERE sku = :sku"), {"sku": sku})
    session.commit()
```

## 4. Projeto

Um cliente reserva unidades por 15 minutos antes do pagamento. Projete as operações e as tabelas. Diga o que acontece quando o tempo acaba e quando dois clientes querem a última unidade.

## 5. As suas perguntas

Prepare duas perguntas sobre a equipe, os testes, a publicação de mudanças ou os primeiros meses de trabalho.

## Para quem entrevista: critérios

Dê a cada critério 0 ponto quando ele não apareceu, 1 quando apareceu com ajuda ou sem um motivo, e 2 quando a pessoa candidata o explicou sem ajuda. Nas perguntas técnicas, use os três critérios de cada uma, na página indicada.

### 1. Apresentação

- Compara pelo menos duas opções
- Dá um resultado, mesmo quando não foi bom

### 3. Revisão de código

- O texto do usuário entra no SQL: injeção. Use um parâmetro
- A assinatura do token não é verificada, então qualquer pessoa pode apagar um produto
- Uma sessão é compartilhada por todas as requisições
- `async def` com uma consulta bloqueante para o event loop
- Apagar um produto que não existe responde 200, em vez de 404, e a lista não tem limite

### 4. Projeto

- Separa a reserva do produto, com um estado e uma expiração
- Deixa o banco decidir quem recebe a última unidade
- Não conta uma reserva expirada, mesmo se a limpeza atrasar
- Define os erros e como testar o tempo

### 5. As suas perguntas

- Faz perguntas que mostram interesse em como a equipe trabalha

## Avaliação

Some os pontos e escreva uma coisa que foi bem e uma para praticar. Com menos da metade dos pontos, estude as lições da parte mais fraca. Entre a metade e 80%, repita a entrevista em alguns dias, com outra pessoa. Acima de 80%, tente o próximo nível ou um tema novo. O máximo aqui é de 42 pontos. Quem dá os pontos são pessoas: nenhum programa e nenhuma IA avalia a entrevista, e o total não prevê o resultado de uma real.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Simulado de entrevista Junior](../junior/README.pt-BR.md) · [Próxima: Simulado de entrevista Senior](../senior/README.pt-BR.md)
