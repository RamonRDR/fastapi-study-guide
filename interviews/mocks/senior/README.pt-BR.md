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

Cada resposta de exemplo é uma boa resposta, não a única. Dê os pontos pelos critérios, e aceite outra solução com um bom motivo. As histórias e os números são exemplos: a pessoa candidata conta os seus.

### 1. Apresentação

- Explica o efeito nos usuários e a causa, sem culpar uma pessoa
- Dá uma mudança duradoura no sistema ou no processo

**Resposta de exemplo:**

- Sou responsável pelo back-end de uma loja. Precisávamos mudar a coluna de preço de um número decimal para um inteiro em centavos, em uma tabela com 30 milhões de linhas.
- O efeito: a migração bloqueou a tabela, e os clientes não conseguiram comprar por 12 minutos. Decidi cancelá-la, o banco voltou ao estado anterior, e avisamos o time de suporte.
- A causa estava no nosso processo: testamos só com uma tabela pequena, e a revisão não perguntou quanto tempo o bloqueio duraria. Qualquer um de nós poderia ter aprovado, e fui eu que aprovei.
- Refizemos em etapas: criar a coluna nova, escrever nas duas, copiar as linhas antigas em grupos pequenos, mudar a leitura e só depois remover a coluna antiga. Desde então, toda migração roda no CI com um limite de tempo para bloqueios, e em uma cópia com o tamanho real antes da publicação.

### 3. Revisão de código

- A chamada bloqueante `charge` dentro de `async def` para todas as requisições do processo
- A quantidade nova é calculada de uma leitura antiga, então uma venda feita durante o pagamento se perde
- Sem uma chave de idempotência, uma requisição repetida cobra de novo
- A fatura está só na memória do processo e pode se perder; um SKU desconhecido dá 500
- Na primeira hora, para o dano e avisa as pessoas afetadas antes de reescrever o código

**Resposta de exemplo:**

- Na primeira hora não reescrevo o código. Desligo a criação de pedidos, ou a limito, e mantenho a leitura. Guardo os logs, comparo os pagamentos com os pedidos para listar quem pagou duas vezes, e aviso o suporte e esses clientes de que o dinheiro será devolvido. Depois confiro o estoque dos produtos da promoção.
- Tudo lento: `charge` bloqueia por até 10 segundos dentro de `async def`, então o event loop para e nenhuma outra requisição do processo avança.
- Estoque errado: o código lê a quantidade, espera o pagamento e grava um número calculado antes dele. Com vários processos, dois pedidos leem 10 e os dois gravam 9, então uma venda se perde.
- Pagamento duplo: a operação ficou lenta, os clientes repetiram a requisição, e não há chave de idempotência. O código também cobra antes de gravar, então uma falha no banco deixa um pagamento sem pedido.
- Dois defeitos menores: `BackgroundTasks` guarda a fatura só na memória, e um reinício a perde; e um SKU desconhecido retorna `None`, então a comparação falha com 500 em vez de 404.
- Correção, a requisição: usar `def` e exigir uma `Idempotency-Key`, única por cliente. Uma transação curta grava o pedido como `pending`, um job para o pagamento, e o estoque com `UPDATE product SET quantity = quantity - :n WHERE sku = :sku AND quantity >= :n`. Se nenhuma linha muda, responder 404 ou 409. Uma chave repetida devolve o mesmo pedido.
- Correção, o pagamento: um worker separado chama `charge` com um limite de tempo e envia a mesma chave ao serviço de pagamento. Com sucesso, marca o pedido como `paid` e cria o job da fatura. Com uma recusa, cancela o pedido e devolve as unidades. Quando o resultado é desconhecido, consulta o serviço de pagamento antes de tentar de novo.
- Antes de religar, testo dois pedidos simultâneos para a última unidade e a mesma chave enviada duas vezes. Depois abro para uma pequena parte dos clientes e acompanho os pagamentos por pedido.

### 4. Projeto

- Pergunta sobre volume, consistência e quem pode mudar o quê
- Registra movimentos e explica como a quantidade continua certa
- Dá a cada parceiro a sua identidade, permissões e limites
- Planeja o contrato, as versões e como os clientes sabem das mudanças
- Diz como observar, recuperar e publicar, e o que fica fora da primeira versão

**Resposta de exemplo:**

- Primeiro as perguntas: quantas requisições e alterações por segundo, e em que horário? Um depósito pode trabalhar sem rede? O aplicativo pode mostrar uma quantidade de alguns segundos atrás? Quais parceiros só leem, e qual estoque cada um pode alterar? Quem decide quando dois números são diferentes?
- Suponho 200 leituras e 20 alterações por segundo, uma leitura que pode ter cinco segundos de atraso, e uma venda que nunca pode usar uma unidade que não existe. Para isso, um serviço FastAPI e um banco PostgreSQL bastam; eu não começaria com microsserviços.
- Dados: `movement` registra cada alteração, com depósito, SKU, diferença, motivo, autor e uma chave de idempotência, e nunca é editado. `stock` tem uma linha por depósito e SKU. Os dois mudam na mesma transação, e `stock` só muda se o resultado não for negativo. Uma tarefa diária compara a soma dos movimentos com `stock`. Uma transferência são dois movimentos com o mesmo número.
- Acesso: cada parceiro tem as próprias credenciais, tokens curtos, scopes como `stock:read` e `stock:write`, e uma lista de depósitos. A consulta filtra por essa lista, então um parceiro não alcança o estoque de outro. O limite de requisições é por parceiro, com 429 e `Retry-After`. No aplicativo, uma pessoa faz login; o aplicativo não carrega um segredo.
- Contrato: `/v1` com OpenAPI, e o CI compara o documento novo com o publicado. Um campo opcional novo fica em `/v1`; uma mudança que quebra clientes cria `/v2`, com seis meses para os parceiros migrarem e uma medida de quem ainda usa a antiga. As mudanças de estoque saem como webhooks assinados, enviados a partir de uma tabela outbox, e `GET /v1/movements?after=...` recupera o que um parceiro perdeu.
- Operação: um ID de requisição em todo log, e métricas de taxa, erros e tempo por parceiro, além da idade do webhook mais antigo não enviado. Backup contínuo, com uma restauração testada todo mês. Migrações em etapas compatíveis, e publicação primeiro em uma instância e um parceiro, com uma volta fácil.
- Fora da primeira versão: trabalho sem rede nos depósitos, previsão de demanda, várias regiões e GraphQL. A primeira versão tem um depósito e dois parceiros. O risco que mais me preocupa é uma contagem inicial errada, então eu contaria os produtos antes do início.

### 5. As suas perguntas

- Faz perguntas que mostram interesse em como a equipe trabalha

**Resposta de exemplo:**

- Conte sobre o último incidente: quem podia decidir durante ele, e o que é diferente hoje por causa dele?
- O que vocês esperam desta posição em seis meses: decisões de arquitetura, apoio a outras pessoas, ou os dois? Como saberíamos que está indo bem?
- Essas perguntas mostram se o time aprende com os problemas e se a responsabilidade vem com o poder de decidir.

## Avaliação

Some os pontos e escreva uma coisa que foi bem e uma para praticar. Com menos da metade dos pontos, estude as lições da parte mais fraca. Entre a metade e 80%, repita a entrevista em alguns dias, com outra pessoa. Acima de 80%, tente o próximo nível ou um tema novo. O máximo aqui é de 50 pontos. Quem dá os pontos são pessoas: nenhum programa e nenhuma IA avalia a entrevista, e o total não prevê o resultado de uma real.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Simulado de entrevista Mid-level](../mid/README.pt-BR.md)
