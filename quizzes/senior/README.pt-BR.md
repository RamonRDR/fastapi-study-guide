# Quiz Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conferir conhecimentos de FastAPI de nível Senior com 12 questões determinísticas

## Como responder

Cada questão tem uma resposta certa. Em todo bloco de código, `app` é uma aplicação FastAPI, e os imports ficaram de fora. Escreva uma letra para cada questão, da 1 à 12, e confira-as na raiz do repositório. O programa só compara letras: ele usa a biblioteca padrão e não salva nada. As explicações ficam no fim da página.

Digite as suas 12 letras no lugar do exemplo:

```bash
python -m scripts.quiz senior ABCDABCDABCD
```

## Questão 1

Um contador fica em uma variável do Python, e o servidor roda com 4 workers. O que o cliente vê?

- **A.** Um contador compartilhado pelos workers
- **B.** Um erro na segunda requisição
- **C.** Valores diferentes, um para cada processo
- **D.** Um contador que é sempre zero

## Questão 2

Duas requisições tiram estoque do mesmo produto ao mesmo tempo. Qual abordagem não perde uma atualização nem permite estoque negativo?

- **A.** Ler a quantidade, calcular em Python e salvar
- **B.** Um UPDATE que subtrai, com a condição `quantity >= amount`
- **C.** Uma variável que diz que o produto está ocupado
- **D.** Repetir a requisição quando a quantidade for negativa

## Questão 3

Qual mudança quebra os clientes existentes?

- **A.** Um query parameter opcional novo
- **B.** Uma operação nova
- **C.** Um exemplo novo na documentação
- **D.** Um parâmetro opcional que vira obrigatório

## Questão 4

O que o header `Sunset` diz ao cliente?

- **A.** A data a partir da qual o recurso pode parar de funcionar
- **B.** A data em que o recurso ficou obsoleto
- **C.** A data em que o cache expira
- **D.** O endereço da versão nova

## Questão 5

O login responde o mesmo 401 para senha errada e usuário desconhecido, mas o segundo é muito mais rápido. Qual é a melhor correção?

- **A.** Responder 404 para o usuário desconhecido
- **B.** Usar um hash mais rápido
- **C.** Verificar um hash falso quando o usuário não existe
- **D.** Tirar a mensagem da resposta

## Questão 6

Por que `jwt.decode` recebe a lista `algorithms`, em vez de confiar no header do token?

- **A.** Para deixar a verificação mais rápida
- **B.** Porque quem ataca controla o header do token
- **C.** Porque o header é cifrado
- **D.** Para escolher a expiração

## Questão 7

Uma BackgroundTask envia uma fatura depois da resposta. O processo para antes do fim. O que acontece com a fatura?

- **A.** O FastAPI a envia quando iniciar de novo
- **B.** Outro worker continua a tarefa
- **C.** O cliente recebe um erro
- **D.** Ela se perde, e ninguém é avisado

## Questão 8

Uma StreamingResponse já enviou a primeira parte quando o gerador falha. Qual status o cliente recebeu?

- **A.** 200
- **B.** 206
- **C.** 500
- **D.** 503

## Questão 9

Qual middleware recebe a requisição primeiro?

```python
# Note is a middleware class of the application.
app.add_middleware(Note, name="A")
app.add_middleware(Note, name="B")
app.add_middleware(Note, name="C")
```

- **A.** A
- **B.** B
- **C.** C
- **D.** A ordem não é definida

## Questão 10

Uma coluna precisa mudar de nome, e o serviço não pode parar. Duas versões do código rodam juntas durante o deploy. Qual plano funciona?

- **A.** Renomeá-la em uma migration logo antes do deploy
- **B.** Criar a nova, gravar nas duas, copiar, trocar a leitura, remover a antiga
- **C.** Publicar o código novo e depois renomeá-la
- **D.** Renomeá-la e usar o downgrade quando algo falhar

## Questão 11

Um modelo perde um campo por acidente, e os testes das rotas ainda passam. Qual teste perceberia?

- **A.** Mais um teste do status
- **B.** Um teste de carga
- **C.** Um teste com um banco falso
- **D.** Uma comparação do documento OpenAPI com uma cópia revisada

## Questão 12

Uma chave de produção foi enviada para um repositório público. O que vem primeiro?

- **A.** Revogar a chave e criar outra
- **B.** Apagar o arquivo em um commit novo
- **C.** Tornar o repositório privado
- **D.** Reescrever o histórico do repositório

## Respostas

**1. C** · Cada worker é um processo com a sua própria memória. Estado compartilhado fica em um banco ou em outro serviço compartilhado.

Dificuldade: Intermediária · Lição: [Workers, concorrência e limites](../../modules/m08/workers-and-concurrency/README.pt-BR.md)

**2. B** · O banco confere e muda em um só passo. Quando `rowcount` é 0, não havia estoque suficiente: responda 409.

Dificuldade: Avançada · Lição: [Transações, constraints e erros de integridade](../../modules/m05/transactions-and-integrity/README.pt-BR.md)

**3. D** · Requisições que funcionavam sem o parâmetro passam a receber 422. As outras mudanças não afetam o que os clientes já enviam.

Dificuldade: Intermediária · Lição: [Revisando uma mudança de contrato](../../modules/m09/contract-review/README.pt-BR.md)

**4. A** · `Deprecation` dá o começo, `Sunset` o fim, e `Link` com `successor-version` o endereço novo.

Dificuldade: Intermediária · Lição: [Depreciação e sunset](../../modules/m09/deprecation/README.pt-BR.md)

**5. C** · O tempo diz quais usuários existem. Com um hash falso, os dois caminhos fazem o mesmo trabalho caro.

Dificuldade: Avançada · Lição: [Hash de senhas](../../modules/m06/password-hashing/README.pt-BR.md)

**6. B** · Um token forjado poderia pedir o algoritmo `none` ou outro. Quem decide o que é aceito é o servidor.

Dificuldade: Avançada · Lição: [Emitindo e validando tokens](../../modules/m06/tokens/README.pt-BR.md)

**7. D** · A tarefa vive na memória do processo. Um trabalho que não pode se perder precisa de uma fila durável ou de uma tabela de pendências.

Dificuldade: Avançada · Lição: [Tarefas em segundo plano](../../modules/m08/background-tasks/README.pt-BR.md)

**8. A** · O status vai antes da primeira parte. Valide e abra os recursos antes de começar, e permita que o cliente perceba um download incompleto.

Dificuldade: Avançada · Lição: [Streaming e respostas grandes](../../modules/m08/streaming-responses/README.pt-BR.md)

**9. C** · Cada um envolve o que foi acrescentado antes, então o último fica do lado de fora.

Dificuldade: Intermediária · Lição: [Middleware e tempo de requisição](../../modules/m08/middleware/README.pt-BR.md)

**10. B** · Em cada passo, o código anterior ainda funciona. Renomear direto quebra uma das duas versões.

Dificuldade: Avançada · Lição: [Evoluindo dados com segurança](../../modules/m05/data-evolution/README.pt-BR.md)

**11. D** · O documento tem todos os campos, então qualquer diferença aparece. Alguém então decide se a mudança é intencional.

Dificuldade: Avançada · Lição: [Testes de contrato e de regressão](../../modules/m07/contract-regression-tests/README.pt-BR.md)

**12. A** · Alguém pode já tê-la copiado. Depois da troca, confira como a chave foi usada e por que ela pôde entrar em um commit.

Dificuldade: Fundamental · Lição: [Segredos, limites de taxa e hardening](../../modules/m06/secrets-and-hardening/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Quiz Mid-level](../mid/README.pt-BR.md) · [Próxima: Desafios](../../challenges/README.pt-BR.md)
