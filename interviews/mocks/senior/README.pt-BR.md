# Simulado de entrevista Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer um simulado de entrevista Senior de 60 minutos e se autoavaliar com a rubrica

## Como fazer a entrevista

Uma pessoa entrevista e a outra é candidata. Quem entrevista abre esta página e compartilha só a tarefa e o código de cada parte, nunca a seção para quem entrevista. Use um relógio e pare cada parte no seu tempo, mesmo que não esteja completa. Se praticar sem outra pessoa, grave a si mesmo e leia a última seção só no fim.

## Cronograma

| Parte | Minutos | Pontos |
| --- | --- | --- |
| Apresentação | 4 | 4 |
| Perguntas técnicas | 16 | 24 |
| Revisão de código | 15 | 10 |
| Projeto | 20 | 10 |
| As suas perguntas | 5 | 2 |
| Total | 60 | 50 |

## 1. Apresentação

Apresente-se e descreva um incidente ou uma migração difícil em que você teve uma responsabilidade. Diga o que mudou depois para que não acontecesse de novo.

## 2. Perguntas técnicas

Faça uma pergunta por vez. Use a pergunta de continuação quando sobrar tempo. As respostas de exemplo e os critérios estão na página de perguntas técnicas.

- 17. Dois clientes compram a última unidade ao mesmo tempo. Como você garante que só um consiga?
- 19. Um campo de uma API pública precisa mudar de tipo. Como você decide se cria uma versão 2, e como aposenta a versão 1?
- 22. O serviço passa de um para vários workers e máquinas. O que pode parar de funcionar?
- 21. Depois de um pedido, o sistema precisa enviar uma fatura. Quando BackgroundTasks basta, e quando você precisa de uma fila?

[Perguntas de entrevista técnica](../../questions/README.pt-BR.md)

## 3. Revisão de código

Depois de uma promoção, alguns clientes pagaram duas vezes, o estoque está errado e todas as operações ficaram lentas. `charge` chama o serviço de pagamento e pode levar 10 segundos. `session` vem de uma dependência para cada requisição. Os imports ficaram de fora. Encontre as causas, diga o que você faz na primeira hora e proponha a correção.

```python
@app.post("/orders", status_code=201)
async def create_order(order: OrderIn, tasks: BackgroundTasks, session: Annotated[Session, Depends(get_session)]):
    find = text("SELECT quantity FROM product WHERE sku = :sku")
    quantity = session.scalar(find, {"sku": order.sku})
    if quantity < order.quantity:
        raise HTTPException(409, "There is not enough stock.")
    payment = charge(order)
    change = text("UPDATE product SET quantity = :quantity WHERE sku = :sku")
    session.execute(change, {"quantity": quantity - order.quantity, "sku": order.sku})
    session.commit()
    tasks.add_task(send_invoice, payment)
    return {"payment": payment}
```

## 4. Projeto

A loja terá cinco depósitos, um aplicativo de celular e 20 parceiros que leem e mudam o estoque por API. Projete o serviço. Comece pelas perguntas que faria antes de desenhar qualquer coisa.

## 5. As suas perguntas

Prepare duas perguntas sobre a equipe, os testes, a publicação de mudanças ou os primeiros meses de trabalho.

## Para quem entrevista: critérios

Dê a cada critério 0 ponto quando ele não apareceu, 1 quando apareceu com ajuda ou sem um motivo, e 2 quando a pessoa candidata o explicou sem ajuda. Nas perguntas técnicas, use os três critérios de cada uma, na página indicada.

### 1. Apresentação

- Explica o efeito nos usuários e a causa, sem culpar uma pessoa
- Dá uma mudança duradoura no sistema ou no processo

### 3. Revisão de código

- A chamada bloqueante `charge` dentro de `async def` para todas as requisições do processo
- A quantidade nova é calculada de uma leitura antiga, então uma venda feita durante o pagamento se perde
- Sem uma chave de idempotência, uma requisição repetida cobra de novo
- A fatura está só na memória do processo e pode se perder; um SKU desconhecido dá 500
- Na primeira hora, para o dano e avisa as pessoas afetadas antes de reescrever o código

### 4. Projeto

- Pergunta sobre volume, consistência e quem pode mudar o quê
- Registra movimentos e explica como a quantidade continua certa
- Dá a cada parceiro a sua identidade, permissões e limites
- Planeja o contrato, as versões e como os clientes sabem das mudanças
- Diz como observar, recuperar e publicar, e o que fica fora da primeira versão

### 5. As suas perguntas

- Faz perguntas que mostram interesse em como a equipe trabalha

## Avaliação

Some os pontos e escreva uma coisa que foi bem e uma para praticar. Com menos da metade dos pontos, estude as lições da parte mais fraca. Entre a metade e 80%, repita a entrevista em alguns dias, com outra pessoa. Acima de 80%, tente o próximo nível ou um tema novo. O máximo aqui é de 50 pontos. Quem dá os pontos são pessoas: nenhum programa e nenhuma IA avalia a entrevista, e o total não prevê o resultado de uma real.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Simulado de entrevista Mid-level](../mid/README.pt-BR.md)
