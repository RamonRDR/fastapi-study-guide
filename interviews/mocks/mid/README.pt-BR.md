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

Cada resposta de exemplo é uma boa resposta, não a única. Dê os pontos pelos critérios, e aceite outra solução com um bom motivo. As histórias e os números são exemplos: a pessoa candidata conta os seus.

### 1. Apresentação

- Compara pelo menos duas opções
- Dá um resultado, mesmo quando não foi bom

**Resposta de exemplo:**

- Trabalho com back-end, e meu último projeto foi uma API de pedidos em FastAPI. O relatório do mês levava 40 segundos, e o gateway interrompia a requisição aos 30.
- Tínhamos duas opções. Uma era aumentar o limite de tempo: era rápida de fazer, mas mantinha uma conexão ocupada e o relatório iria crescer. A outra era responder 202 e gerar o relatório em um worker separado: dava mais trabalho, com uma fila e mais uma operação para ler o status.
- Propus a segunda, e os erros de tempo pararam. Mas publicamos sem um alerta para a fila, e um dia o worker ficou parado por duas horas até um cliente nos avisar. Hoje eu criaria o alerta junto com o worker.

### 3. Revisão de código

- O texto do usuário entra no SQL: injeção. Use um parâmetro
- A assinatura do token não é verificada, então qualquer pessoa pode apagar um produto
- Uma sessão é compartilhada por todas as requisições
- `async def` com uma consulta bloqueante para o event loop
- Apagar um produto que não existe responde 200, em vez de 404, e a lista não tem limite

**Resposta de exemplo:**

- Dois problemas impedem o merge porque qualquer pessoa pode explorá-los. Na lista, `q` entra no texto do SQL, então uma aspa muda a consulta. Eu escreveria `WHERE name LIKE :pattern` e enviaria `{"pattern": f"%{q}%"}` como parâmetro.
- Na exclusão, `verify_signature: False` aceita um token escrito por qualquer pessoa. Eu chamaria `jwt.decode(token, key, algorithms=["HS256"])`, exigiria a expiração, responderia 401 a um token inválido, e depois conferiria a permissão para excluir, com 403.
- A `session` compartilhada também impede o merge. Uma sessão não é segura para requisições simultâneas: uma pode confirmar ou cancelar o trabalho de outra. Eu criaria uma sessão por requisição em uma dependência com `yield`.
- `async def` com uma consulta síncrona para o event loop, e todas as requisições esperam. A correção é pequena, então eu a pediria agora: usar `def`, e o FastAPI executa a função em uma thread.
- Duas coisas podem esperar o próximo pull request, com uma issue registrada: 404 quando `rowcount` é 0 na exclusão, e paginação com um máximo na lista. Se a tabela já é grande, o limite não pode esperar.
- Junto com as correções eu pediria testes: uma busca com aspa, um token assinado com outra chave e um usuário sem permissão.

### 4. Projeto

- Separa a reserva do produto, com um estado e uma expiração
- Deixa o banco decidir quem recebe a última unidade
- Não conta uma reserva expirada, mesmo se a limpeza atrasar
- Define os erros e como testar o tempo

**Resposta de exemplo:**

- Tabelas: `product` guarda a quantidade física. `reservation` tem `id`, `sku`, `customer_id`, `quantity`, `status` (`active`, `paid` ou `cancelled`) e `expires_at`, em UTC. As unidades disponíveis são a quantidade física menos a soma das reservas que estão `active` e têm `expires_at` depois de agora.
- Operações: `POST /reservations` responde 201 com `Location` e `expires_at`; `GET /reservations/{id}` mostra o status; `POST /reservations/{id}/payment` confirma; `DELETE /reservations/{id}` cancela e responde 204. O cliente vem do token, nunca do corpo.
- A última unidade: em uma transação, bloqueio a linha do produto com `SELECT ... FOR UPDATE`, calculo as unidades disponíveis e insiro a reserva. O segundo cliente espera o bloqueio, vê zero e recebe 409. Uma verificação em Python sem o bloqueio deixaria os dois passarem. O custo é uma fila curta em um produto muito procurado.
- Quando o tempo acaba, nada precisa rodar: o cálculo já ignora a reserva. Uma tarefa periódica só limpa linhas antigas, então um atraso nela não prende nenhuma unidade.
- O pagamento pode terminar no último segundo. Eu primeiro autorizaria o valor, sem cobrar. Depois, em uma transação com o mesmo bloqueio, confiro se a reserva ainda vale, marco como `paid` e reduzo a quantidade física. Em seguida capturo o valor, ou cancelo a autorização se a reserva expirou.
- Erros: 404 para um produto que não existe ou uma reserva de outro cliente, 409 para unidades indisponíveis ou uma reserva expirada, e 422 para uma quantidade inválida. Uma `Idempotency-Key` na criação evita duas reservas quando o cliente repete a requisição.
- Testes: a hora vem de uma dependência, `get_now`, e o teste a substitui para ir a 14:59 e a 15:00, sem esperar. A disputa pela última unidade precisa de um teste com duas transações simultâneas no banco real, porque o SQLite não tem `FOR UPDATE`.

### 5. As suas perguntas

- Faz perguntas que mostram interesse em como a equipe trabalha

**Resposta de exemplo:**

- Quando uma mudança causa um problema em produção, como vocês voltam atrás, e quanto tempo isso leva?
- Qual parte do sistema o time quer melhorar neste ano, e o que impediu isso até agora?
- Essas perguntas pedem casos reais. As respostas mostram se o time consegue publicar sem medo e se tem tempo para a qualidade.

## Avaliação

Some os pontos e escreva uma coisa que foi bem e uma para praticar. Com menos da metade dos pontos, estude as lições da parte mais fraca. Entre a metade e 80%, repita a entrevista em alguns dias, com outra pessoa. Acima de 80%, tente o próximo nível ou um tema novo. O máximo aqui é de 42 pontos. Quem dá os pontos são pessoas: nenhum programa e nenhuma IA avalia a entrevista, e o total não prevê o resultado de uma real.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Simulado de entrevista Junior](../junior/README.pt-BR.md) · [Próxima: Simulado de entrevista Senior](../senior/README.pt-BR.md)
