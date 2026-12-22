# Perguntas de entrevista técnica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Preparar respostas para 24 perguntas de entrevista técnica com rubricas

## Como praticar

Escolha um nível e responda em voz alta, sem ler a resposta de exemplo. Dois ou três minutos por pergunta bastam. Grave a sua resposta ou peça para outra pessoa ouvir. Só então leia a resposta abaixo, avalie o que você disse e responda a pergunta de continuação. A resposta de exemplo é uma boa resposta, não um texto para decorar: use as suas palavras e os seus exemplos.

## Rubrica

Cada pergunta tem três critérios. Dê pontos a cada um:

- **0**: você não citou, ou estava errado.
- **1**: você citou, sem um motivo ou um exemplo.
- **2**: você explicou com um motivo ou um exemplo.

O máximo é de 6 pontos por pergunta e 48 por nível. Com 0 a 2 pontos, estude a lição de novo. Com 3 ou 4, pratique o critério que faltou. Com 5 ou 6, passe para a pergunta de continuação ou para o próximo nível. Quem dá os pontos é uma pessoa: nenhum programa e nenhuma IA avalia as respostas, e o total não prevê o resultado de uma entrevista real.

## Perguntas

### Junior

1. O que o FastAPI faz, e qual é o papel do Starlette, do Pydantic e do Uvicorn?
2. Como o FastAPI decide se um parâmetro vem do caminho, da query string ou do corpo?
3. Quando uma API responde 404, 409 e 422? Dê um exemplo de cada um.
4. Por que você usaria modelos diferentes para a entrada e a saída do mesmo recurso?
5. Qual é a diferença entre PUT e PATCH, e como você escreve um PATCH com o Pydantic?
6. O que é uma dependência no FastAPI, e por que não simplesmente chamar a função dentro da rota?
7. Qual status, header e corpo você enviaria depois de criar um produto? E depois de apagá-lo?
8. De onde vem a página /docs, e o que você pode fazer para melhorá-la?

### Mid-level

9. Quando você escreve uma rota com async def, e quando com def?
10. Como você dá uma sessão de banco a cada requisição, e por que não compartilhar uma só?
11. Uma lista fica lenta quando o número de itens cresce. Como você encontra e corrige um problema de N+1?
12. Descreva o caminho de um login com JWT, da senha até uma rota protegida.
13. Como você testa uma API que usa um banco de dados e autenticação?
14. Os clientes reclamam que cada erro da sua API tem um formato diferente. O que você faz?
15. Compare a paginação com offset e a paginação com cursor.
16. Como você guarda senhas, e por que SHA-256 não basta?

### Senior

17. Dois clientes compram a última unidade ao mesmo tempo. Como você garante que só um consiga?
18. Você precisa dividir a coluna name em first_name e last_name sem parar o serviço. Qual é o seu plano?
19. Um campo de uma API pública precisa mudar de tipo. Como você decide se cria uma versão 2, e como aposenta a versão 1?
20. Um endpoint tem um bom tempo médio, mas alguns clientes esperam cinco segundos. Como você investiga?
21. Depois de um pedido, o sistema precisa enviar uma fatura. Quando BackgroundTasks basta, e quando você precisa de uma fila?
22. O serviço passa de um para vários workers e máquinas. O que pode parar de funcionar?
23. Quando vale a pena separar rotas, serviços e acesso a dados? Quando é exagero?
24. Você revisa uma API uma semana antes de ela ir para produção. O que confere primeiro?

## Respostas e rubricas

### 1. O que o FastAPI faz, e qual é o papel do Starlette, do Pydantic e do Uvicorn?

Junior · Dificuldade: Fundamental · Lição: [O que é o FastAPI](../../modules/m00/what-is-fastapi/README.pt-BR.md)

**Resposta de exemplo:** O Uvicorn é o servidor: recebe as conexões e fala ASGI com a aplicação. O Starlette dá ao FastAPI as rotas, requisições, respostas e middleware. O Pydantic valida e converte os dados. O FastAPI junta tudo: a partir dos tipos da minha função, ele valida a requisição, resolve as dependências e escreve o documento OpenAPI.

**Critérios:**

- Separa o servidor da aplicação e cita o ASGI entre eles
- Diz que o Pydantic valida dados e o Starlette cuida do HTTP
- Explica que os tipos da função criam a validação e a documentação

**Continuação:** O que acontece se você iniciar a aplicação sem um servidor como o Uvicorn?

### 2. Como o FastAPI decide se um parâmetro vem do caminho, da query string ou do corpo?

Junior · Dificuldade: Fundamental · Lição: [Recebendo um corpo de requisição](../../modules/m01/request-body-basics/README.pt-BR.md)

**Resposta de exemplo:** Se o nome está no caminho da rota, é um path parameter. Se o tipo é simples, como int ou str, vem da query string. Se o tipo é um modelo do Pydantic, vem do corpo JSON. Quando preciso de outra coisa, digo isso com Annotated e Query, Header, Cookie, Form ou Body.

**Critérios:**

- Dá a regra do nome no caminho
- Distingue tipos simples de modelos do Pydantic
- Mostra como mudar a origem com Annotated

**Continuação:** Como você torna um query parameter obrigatório?

### 3. Quando uma API responde 404, 409 e 422? Dê um exemplo de cada um.

Junior · Dificuldade: Intermediária · Lição: [Lendo erros de validação (422)](../../modules/m02/validation-errors/README.pt-BR.md)

**Resposta de exemplo:** 404: o endereço ou o produto não existe. 409: a requisição é válida, mas conflita com o estado atual, como criar um SKU que já existe. 422: os dados não seguem as regras, como uma quantidade negativa. O FastAPI envia o 422 antes de a minha função rodar; eu lanço 404 e 409 com HTTPException.

**Critérios:**

- Dá um exemplo certo de cada status
- Sabe que a validação roda antes da função
- Diz que esses são erros que o cliente pode corrigir, ao contrário do 500

**Continuação:** Por que 200 com uma mensagem de erro no corpo é uma má ideia?

### 4. Por que você usaria modelos diferentes para a entrada e a saída do mesmo recurso?

Junior · Dificuldade: Intermediária · Lição: [Modelos separados de entrada e saída](../../modules/m02/input-output-models/README.pt-BR.md)

**Resposta de exemplo:** O cliente não deve escolher campos como o ID, nem receber campos como o custo ou o hash de uma senha. Com um modelo para a criação e outro para a resposta, cada um diz exatamente o que é permitido. Se o banco mudar, o contrato público não muda por acidente.

**Critérios:**

- Protege campos que o cliente não pode escrever
- Protege campos que o cliente não pode ver
- Liga o modelo de saída ao response_model ou ao tipo de retorno

**Continuação:** O que acontece com um campo a mais que a sua função devolve?

### 5. Qual é a diferença entre PUT e PATCH, e como você escreve um PATCH com o Pydantic?

Junior · Dificuldade: Fundamental · Lição: [Atualizações parciais com PATCH](../../modules/m02/partial-updates/README.pt-BR.md)

**Resposta de exemplo:** O PUT substitui o recurso inteiro, então o cliente envia todos os campos. O PATCH muda só o que foi enviado. No modelo do PATCH, os campos são opcionais, e eu uso model_dump com exclude_unset=True para separar um campo que não foi enviado de um enviado com um valor.

**Critérios:**

- Explica substituição e mudança parcial
- Usa exclude_unset ou uma ideia equivalente
- Percebe a diferença entre um campo ausente e null

**Continuação:** O PUT é idempotente? E o PATCH?

### 6. O que é uma dependência no FastAPI, e por que não simplesmente chamar a função dentro da rota?

Junior · Dificuldade: Intermediária · Lição: [Injeção de dependências com Depends](../../modules/m03/dependency-injection/README.pt-BR.md)

**Resposta de exemplo:** É uma função que o FastAPI chama antes da rota, com parâmetros lidos da requisição. A rota só declara o que precisa. A regra é escrita uma vez, os parâmetros dela aparecem na documentação, um recurso pode ser fechado com yield, e os testes podem substituí-la com dependency_overrides.

**Critérios:**

- Diz que o FastAPI chama a função e lê os parâmetros dela
- Dá um uso real, como uma sessão ou o usuário atual
- Cita uma vantagem sobre a chamada direta

**Continuação:** O que acontece quando duas dependências da mesma requisição precisam da mesma terceira?

### 7. Qual status, header e corpo você enviaria depois de criar um produto? E depois de apagá-lo?

Junior · Dificuldade: Fundamental · Lição: [Escolhendo status codes](../../modules/m01/status-codes/README.pt-BR.md)

**Resposta de exemplo:** Depois da criação: 201, o header Location com o endereço do produto novo, e o produto no corpo, com os campos criados pelo servidor. Depois de apagar: 204 sem corpo. Se o produto não existe, 404.

**Critérios:**

- Usa 201 e 204 nos lugares certos
- Cita Location para a criação
- Sabe que 204 não tem corpo e que o FastAPI usa 200 por padrão

**Continuação:** O que deve acontecer quando o cliente apaga o mesmo produto duas vezes?

### 8. De onde vem a página /docs, e o que você pode fazer para melhorá-la?

Junior · Dificuldade: Fundamental · Lição: [Documentação interativa: Swagger UI e ReDoc](../../modules/m00/interactive-docs/README.pt-BR.md)

**Resposta de exemplo:** O FastAPI cria um documento OpenAPI a partir das rotas, dos tipos e dos modelos, e o serve em /openapi.json. O Swagger UI só mostra esse documento. Eu o melhoro com bons nomes, um resumo e uma descrição, exemplos nos campos, tags e os erros que cada operação pode enviar.

**Critérios:**

- Separa o documento OpenAPI da página que o mostra
- Diz que o documento vem do código
- Dá pelo menos duas melhorias concretas

**Continuação:** Esconder o /docs em produção protege a API?

### 9. Quando você escreve uma rota com async def, e quando com def?

Mid-level · Dificuldade: Intermediária · Lição: [Path operations síncronas ou assíncronas](../../modules/m08/sync-vs-async/README.pt-BR.md)

**Resposta de exemplo:** Com async def, a rota roda no event loop, então tudo que é lento dentro dela precisa usar await com uma biblioteca async. Com def, o FastAPI a roda em um pool de threads, então uma chamada bloqueante, como uma sessão comum de banco, não para as outras requisições. O pior caso é uma chamada bloqueante dentro de async def. Para cálculo pesado, nenhum dos dois ajuda: use outro processo.

**Critérios:**

- Diz onde cada tipo de rota roda
- Identifica a chamada bloqueante dentro de async def como o erro principal
- Conhece o limite das threads ou o caso do cálculo pesado

**Continuação:** Como você descobriria que uma rota está bloqueando o event loop?

### 10. Como você dá uma sessão de banco a cada requisição, e por que não compartilhar uma só?

Mid-level · Dificuldade: Intermediária · Lição: [Uma sessão por requisição](../../modules/m05/session-per-request/README.pt-BR.md)

**Resposta de exemplo:** Um engine vive durante toda a aplicação e tem o pool de conexões. Uma dependência com yield abre uma Session para cada requisição e a fecha no fim. Uma sessão guarda os objetos e a transação de uma unidade de trabalho e não é segura para várias threads: se for compartilhada, uma requisição vê ou desfaz as mudanças de outra.

**Critérios:**

- Separa o engine da sessão
- Usa uma dependência que fecha a sessão também depois de um erro
- Explica o risco de compartilhar a transação ou os objetos

**Continuação:** Onde você chama commit: na rota, no serviço ou na dependência?

### 11. Uma lista fica lenta quando o número de itens cresce. Como você encontra e corrige um problema de N+1?

Mid-level · Dificuldade: Intermediária · Lição: [Relacionamentos e estratégias de carregamento](../../modules/m05/relationships/README.pt-BR.md)

**Resposta de exemplo:** Conto as consultas de uma requisição, com o log do engine ou um evento. Se há uma consulta para a lista e mais uma para cada item, um relacionamento está sendo carregado dentro do loop. Eu o carrego junto com selectinload, ou joinedload quando é um só objeto, e só as colunas que a resposta usa. Depois escrevo um teste que limita o número de consultas.

**Critérios:**

- Mede o número de consultas antes de mudar o código
- Explica de onde vêm as consultas a mais
- Corrige com carregamento antecipado e evita que volte

**Continuação:** Quando carregar tudo junto pode ser pior?

### 12. Descreva o caminho de um login com JWT, da senha até uma rota protegida.

Mid-level · Dificuldade: Intermediária · Lição: [Emitindo e validando tokens](../../modules/m06/tokens/README.pt-BR.md)

**Resposta de exemplo:** O cliente envia o usuário e a senha em um formulário, com HTTPS. O servidor compara a senha com o hash salvo e assina um token com o usuário e uma expiração curta. O cliente o envia em Authorization: Bearer. Uma dependência verifica a assinatura, o algoritmo e a expiração, carrega o usuário e responde 401 se algo está errado. Outra confere a permissão e responde 403.

**Critérios:**

- Descreve os passos na ordem certa
- Verifica assinatura, algoritmo e expiração
- Separa autenticação, 401, de autorização, 403

**Continuação:** Como você encerra o acesso de um usuário antes de o token expirar?

### 13. Como você testa uma API que usa um banco de dados e autenticação?

Mid-level · Dificuldade: Intermediária · Lição: [Uma estratégia de testes para APIs](../../modules/m07/testing-strategy/README.pt-BR.md)

**Resposta de exemplo:** Uso o TestClient e olho o status e o corpo, como um cliente faria. Cada teste recebe o seu próprio banco, com dependency_overrides na sessão. Na maioria dos testes, substituo o usuário atual; alguns usam o login real, um token errado e um usuário sem permissão. As regras de negócio têm testes diretos, sem HTTP. Também testo os erros, não só o sucesso.

**Critérios:**

- Isola os dados de cada teste
- Usa overrides, mas mantém alguns testes com a autenticação real
- Testa erros e permissões, não só o sucesso

**Continuação:** O que um teste com SQLite pode esconder quando a produção usa PostgreSQL?

### 14. Os clientes reclamam que cada erro da sua API tem um formato diferente. O que você faz?

Mid-level · Dificuldade: Intermediária · Lição: [Um contrato de erro consistente](../../modules/m04/error-contract/README.pt-BR.md)

**Resposta de exemplo:** Escolho um formato, como application/problem+json da RFC 9457, com um código estável para programas e um texto para pessoas. Depois registro handlers para as exceções do meu código, para a HTTPException do Starlette, para a validação e para as inesperadas. O último não mostra detalhes internos. Documento os erros e testo cada um. Se o formato mudar para clientes existentes, é preciso uma versão nova ou uma transição.

**Critérios:**

- Define um formato com um campo estável para programas
- Cobre erros de validação, do framework e inesperados
- Protege detalhes internos e clientes existentes

**Continuação:** O que você registra no log e não envia ao cliente?

### 15. Compare a paginação com offset e a paginação com cursor.

Mid-level · Dificuldade: Avançada · Lição: [Paginação, filtros e ordenação](../../modules/m04/pagination/README.pt-BR.md)

**Resposta de exemplo:** O offset é simples e permite ir a qualquer página, mas o banco lê e descarta todas as linhas anteriores, e uma inserção entre duas requisições repete ou esconde itens. Um cursor guarda a posição do último item, como a data e o ID, então cada página custa o mesmo e não se desloca. Em troca, não há como pular para a página 50. Os dois precisam de uma ordem única e de um limite máximo.

**Critérios:**

- Dá uma vantagem e um problema de cada
- Exige uma ordem única
- Exige um tamanho máximo para a página

**Continuação:** Você devolveria sempre o número total de itens?

### 16. Como você guarda senhas, e por que SHA-256 não basta?

Mid-level · Dificuldade: Intermediária · Lição: [Hash de senhas](../../modules/m06/password-hashing/README.pt-BR.md)

**Resposta de exemplo:** Guardo só um hash feito para senhas, como o Argon2id, com um salt aleatório para cada uma, por meio de uma biblioteca conhecida. SHA-256 é rápido, então quem tem a tabela vazada pode tentar bilhões de senhas. O Argon2 é lento e usa memória de propósito. Os parâmetros ficam salvos com o hash, então posso reforçá-los depois, no próximo login.

**Critérios:**

- Usa um hash lento feito para senhas, com salt
- Explica o ataque depois de um vazamento
- Usa uma biblioteca e nunca escreve a senha em um log

**Continuação:** Para que serve o salt, se ele fica salvo ao lado do hash?

### 17. Dois clientes compram a última unidade ao mesmo tempo. Como você garante que só um consiga?

Senior · Dificuldade: Avançada · Lição: [Transações, constraints e erros de integridade](../../modules/m05/transactions-and-integrity/README.pt-BR.md)

**Resposta de exemplo:** Ler a quantidade e salvar o resultado depois perde uma atualização. Coloco a condição na própria mudança: UPDATE com quantity >= n no WHERE, e confiro o número de linhas. Se for zero, respondo 409. O pedido e o estoque vão na mesma transação, e uma constraint CHECK impede um valor negativo. Quando a regra envolve mais linhas, uso um lock ou uma coluna de versão. Para requisições repetidas, acrescento uma chave de idempotência.

**Critérios:**

- Mostra como a atualização se perde
- Deixa o banco decidir, em um só passo ou com um lock
- Mantém o pedido e o estoque em uma transação

**Continuação:** Por que um lock em Python não resolve isso com quatro workers?

### 18. Você precisa dividir a coluna name em first_name e last_name sem parar o serviço. Qual é o seu plano?

Senior · Dificuldade: Avançada · Lição: [Evoluindo dados com segurança](../../modules/m05/data-evolution/README.pt-BR.md)

**Resposta de exemplo:** Primeiro acrescento as duas colunas, aceitando NULL. Depois publico um código que grava na antiga e nas novas, e copio as linhas antigas em lotes pequenos. Depois de conferir os dados, publico um código que lê as novas. Só quando nenhuma versão usa a coluna antiga eu a removo. Cada passo funciona com a versão anterior, então posso voltar. Também decido quem corrige os nomes que não podem ser divididos automaticamente.

**Critérios:**

- Separa o plano em passos compatíveis com duas versões
- Copia e confere os dados antigos
- Diz como voltar e quando a coluna antiga pode sair

**Continuação:** Qual é o risco de um downgrade que remove as colunas novas?

### 19. Um campo de uma API pública precisa mudar de tipo. Como você decide se cria uma versão 2, e como aposenta a versão 1?

Senior · Dificuldade: Avançada · Lição: [Estratégias de versionamento de API](../../modules/m09/versioning-strategies/README.pt-BR.md)

**Resposta de exemplo:** Mudar um tipo quebra clientes. Primeiro tento uma mudança compatível: um campo novo ao lado do antigo. Se muita coisa muda, crio a versão 2, com as mesmas regras de negócio e só outra camada de modelos. Na versão 1, marco como obsoleta, envio Deprecation, Sunset e Link, aviso os clientes e meço quem ainda a usa. Eu a desligo depois da data anunciada, quando o uso é conhecido.

**Critérios:**

- Reconhece a mudança que quebra e tenta uma compatível
- Não duplica as regras de negócio entre versões
- Anuncia uma data e mede o uso antes de desligar

**Continuação:** Como um teste avisa que uma mudança quebra o contrato?

### 20. Um endpoint tem um bom tempo médio, mas alguns clientes esperam cinco segundos. Como você investiga?

Senior · Dificuldade: Avançada · Lição: [Medindo desempenho](../../modules/m08/measuring-performance/README.pt-BR.md)

**Resposta de exemplo:** A média esconde os casos lentos, então olho percentis, como p95 e p99, e o que as requisições lentas têm em comum: cliente, tamanho, horário. Depois divido o tempo de uma requisição: espera por conexão, consultas, chamadas externas, serialização. Confiro chamadas bloqueantes em async def e um pool cheio. Mudo uma coisa, meço de novo com dados parecidos e defino um limite e um alerta.

**Critérios:**

- Usa percentis e grupos em vez da média
- Divide o tempo antes de propor uma correção
- Mede de novo depois de uma mudança

**Continuação:** Quando você acrescentaria um cache, e que problema novo ele traz?

### 21. Depois de um pedido, o sistema precisa enviar uma fatura. Quando BackgroundTasks basta, e quando você precisa de uma fila?

Senior · Dificuldade: Avançada · Lição: [Tarefas em segundo plano](../../modules/m08/background-tasks/README.pt-BR.md)

**Resposta de exemplo:** BackgroundTasks roda no mesmo processo, depois da resposta. Basta para um trabalho curto que pode se perder, como uma métrica. Uma fatura não pode se perder, então salvo a pendência na mesma transação do pedido, e outro processo a lê, tenta de novo depois de um erro e registra o resultado. Como uma tentativa pode se repetir, o envio precisa ser idempotente. Também acompanho a pendência mais antiga.

**Critérios:**

- Explica o que se perde quando o processo para
- Salva o trabalho pendente junto com o pedido
- Planeja novas tentativas e entregas repetidas

**Continuação:** O que você faz com uma fatura que falha em todas as tentativas?

### 22. O serviço passa de um para vários workers e máquinas. O que pode parar de funcionar?

Senior · Dificuldade: Avançada · Lição: [Workers, concorrência e limites](../../modules/m08/workers-and-concurrency/README.pt-BR.md)

**Resposta de exemplo:** Tudo que está na memória do processo: caches, contadores, limites de taxa, locks e sessões de usuários passam a ter uma cópia em cada um, então vão para um banco ou um serviço compartilhado. Tarefas no lifespan rodam uma vez por processo, e as migrations precisam rodar uma vez, antes. Arquivos locais não são compartilhados. As conexões se multiplicam: workers vezes o tamanho do pool precisa caber no banco. A verificação de saúde e o encerramento também precisam funcionar em cada processo.

**Critérios:**

- Encontra o estado em memória e o move
- Calcula o total de conexões com o banco
- Separa o que roda uma vez do que roda em cada processo

**Continuação:** Como você troca a versão sem perder requisições?

### 23. Quando vale a pena separar rotas, serviços e acesso a dados? Quando é exagero?

Senior · Dificuldade: Intermediária · Lição: [Separando rotas, serviços e repositórios](../../modules/m03/service-layer/README.pt-BR.md)

**Resposta de exemplo:** Eu separo quando há regras de negócio usadas em mais de um lugar, como uma API e uma tarefa agendada, ou quando quero testá-las sem HTTP. A rota traduz o HTTP, o serviço decide e lança as suas próprias exceções. Em um CRUD pequeno sem regras, uma camada que só repassa a chamada acrescenta arquivos e nenhum valor. Começo simples e movo a regra quando ela aparece.

**Critérios:**

- Dá um motivo concreto para separar
- Mantém o HTTP fora das regras de negócio
- Reconhece o custo de uma camada sem regra

**Continuação:** Como você introduz essa separação em um projeto grande que já existe?

### 24. Você revisa uma API uma semana antes de ela ir para produção. O que confere primeiro?

Senior · Dificuldade: Avançada · Lição: [Segredos, limites de taxa e hardening](../../modules/m06/secrets-and-hardening/README.pt-BR.md)

**Resposta de exemplo:** Começo pelo que não pode ser desfeito. Dados: existe um backup testado, e as migrations foram testadas com uma cópia? Acesso: quais rotas funcionam sem autenticação, e um usuário consegue ler os dados de outro? Segredos: estão fora do repositório e são diferentes em cada ambiente? Depois, limites de tamanho e de taxa, timeouts, erros sem detalhes internos, logs sem dados pessoais, saúde, alertas e como voltar. Cada achado recebe uma prioridade e um responsável.

**Critérios:**

- Ordena as verificações por risco, em vez de uma lista sem prioridade
- Confere se um usuário alcança os dados de outro
- Inclui a recuperação: backup, alerta e volta à versão anterior

**Continuação:** Que achado faria você adiar o lançamento?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Desafios](../../challenges/README.pt-BR.md) · [Próxima: Simulado de entrevista Junior](../mocks/junior/README.pt-BR.md)
