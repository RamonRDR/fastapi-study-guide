# Quiz Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conferir conhecimentos de FastAPI de nível Mid-level com 12 questões determinísticas

## Como responder

Cada questão tem uma resposta certa. Em todo bloco de código, `app` é uma aplicação FastAPI, e os imports ficaram de fora. Escreva uma letra para cada questão, da 1 à 12, e confira-as na raiz do repositório. O programa só compara letras: ele usa a biblioteca padrão e não salva nada. As explicações ficam no fim da página.

Digite as suas 12 letras no lugar do exemplo:

```bash
python -m scripts.quiz mid ABCDABCDABCD
```

## Questão 1

A rota lança uma exceção. O que acontece com a conexão?

```python
events = []


def get_connection():
    events.append("open")
    try:
        yield "connection"
    finally:
        events.append("close")
```

- **A.** Fica aberta até o servidor parar
- **B.** É fechada, porque `finally` sempre roda
- **C.** Só é fechada quando a rota dá certo
- **D.** O FastAPI abre outra

## Questão 2

Duas dependências da mesma requisição usam `Depends(get_user)`. Quantas vezes `get_user` roda por padrão?

- **A.** Uma vez na requisição
- **B.** Duas vezes na requisição
- **C.** Uma vez para a aplicação inteira
- **D.** Uma vez para cada worker

## Questão 3

Uma lista tem 10 produtos, e o código lê `product.tags` de cada um com o carregamento padrão. Quantas consultas rodam?

- **A.** 1
- **B.** 2
- **C.** 10
- **D.** 11

## Questão 4

`session.commit()` lança IntegrityError porque o SKU já existe. O que precisa vir antes de usar a mesma sessão de novo?

- **A.** `session.commit()`
- **B.** `session.refresh(product)`
- **C.** `session.rollback()`
- **D.** `session.flush()`

## Questão 5

Uma tabela com linhas precisa de uma coluna nova obrigatória. Qual ordem é segura?

- **A.** Criar opcional, preencher as linhas, tornar obrigatória
- **B.** Criar obrigatória e depois preencher as linhas
- **C.** Apagar as linhas e depois criar obrigatória
- **D.** Criar a tabela de novo com `create_all`

## Questão 6

Quem consegue ler as claims de um JWT assinado?

- **A.** Só o servidor que tem a chave
- **B.** Só o usuário que fez login
- **C.** Ninguém, porque são cifradas
- **D.** Qualquer pessoa que tenha o token

## Questão 7

O token é válido, mas o usuário não tem a permissão da rota. Qual status é o certo?

- **A.** 401
- **B.** 403
- **C.** 404
- **D.** 422

## Questão 8

A API permite só a origem `https://shop.example`. Um programa que não é um navegador a chama. O que acontece?

- **A.** A API responde 401
- **B.** A API responde 403
- **C.** O programa recebe a resposta normal
- **D.** A conexão é recusada

## Questão 9

Em `app.dependency_overrides[key] = fake`, o que é `key`?

- **A.** O nome da função, como texto
- **B.** A função original
- **C.** O endereço da rota
- **D.** O tipo do parâmetro

## Questão 10

O lifespan cria as tabelas. Em que caso ele roda em um teste?

- **A.** Quando `TestClient(app)` é criado
- **B.** Na primeira requisição do cliente
- **C.** Antes de cada requisição
- **D.** Dentro de `with TestClient(app) as client:`

## Questão 11

Qual rota para as outras requisições do mesmo processo enquanto espera?

- **A.** `async def` com `time.sleep(1)`
- **B.** `async def` com `await asyncio.sleep(1)`
- **C.** `def` com `time.sleep(1)`
- **D.** Nenhuma delas

## Questão 12

Uma lista paginada usa LIMIT e OFFSET sem ORDER BY. Qual é o risco?

- **A.** O banco recusa a consulta
- **B.** O total de itens fica errado
- **C.** Um item pode se repetir ou faltar entre as páginas
- **D.** As páginas vêm sempre na ordem de criação

## Respostas

**1. B** · A exceção da rota entra na dependência no `yield`. Sem `finally`, a última linha não rodaria.

Dificuldade: Intermediária · Lição: [Dependências de classe e dependências com yield](../../modules/m03/class-and-yield-dependencies/README.pt-BR.md)

**2. A** · O resultado é guardado só durante a requisição. `use_cache=False` pede uma chamada nova.

Dificuldade: Fundamental · Lição: [Subdependências, cache e aliases com Annotated](../../modules/m03/sub-dependencies/README.pt-BR.md)

**3. D** · Uma consulta para a lista e uma para cada produto. Com `selectinload`, seriam 2.

Dificuldade: Intermediária · Lição: [Relacionamentos e estratégias de carregamento](../../modules/m05/relationships/README.pt-BR.md)

**4. C** · A transação que falhou precisa ser desfeita. Até lá, a sessão recusa trabalho novo com PendingRollbackError.

Dificuldade: Intermediária · Lição: [Transações, constraints e erros de integridade](../../modules/m05/transactions-and-integrity/README.pt-BR.md)

**5. A** · Sem um valor padrão, o banco recusa uma coluna obrigatória quando há linhas. `create_all` não muda uma tabela que existe.

Dificuldade: Avançada · Lição: [Migrations com Alembic](../../modules/m05/alembic-migrations/README.pt-BR.md)

**6. D** · A assinatura impede mudanças, não a leitura. Nunca coloque uma senha ou dados privados no token.

Dificuldade: Intermediária · Lição: [Emitindo e validando tokens](../../modules/m06/tokens/README.pt-BR.md)

**7. B** · 401 pede uma identidade válida. Com 403, a identidade é conhecida, e fazer login de novo com as mesmas permissões não ajuda.

Dificuldade: Fundamental · Lição: [Scopes e autorização por papéis](../../modules/m06/scopes-and-roles/README.pt-BR.md)

**8. C** · O CORS é aplicado pelo navegador. Ele não protege a API de outros clientes: para isso, use autenticação.

Dificuldade: Fundamental · Lição: [Configuração de CORS](../../modules/m06/cors/README.pt-BR.md)

**9. B** · É o mesmo objeto dado ao `Depends`. Um nome como texto é ignorado sem erro, e a dependência real roda.

Dificuldade: Intermediária · Lição: [Sobrescrita de dependências](../../modules/m07/dependency-overrides/README.pt-BR.md)

**10. D** · Só o bloco `with` inicia e encerra a aplicação. Sem ele, as requisições funcionam, mas o lifespan não roda.

Dificuldade: Intermediária · Lição: [Testando com TestClient](../../modules/m07/test-client/README.pt-BR.md)

**11. A** · Uma rota `async def` roda no event loop, então uma chamada bloqueante o para. Uma rota `def` roda em uma thread do pool.

Dificuldade: Avançada · Lição: [Path operations síncronas ou assíncronas](../../modules/m08/sync-vs-async/README.pt-BR.md)

**12. C** · Sem ORDER BY, o banco não promete uma ordem. Ordene por algo único, como o nome e depois o ID.

Dificuldade: Intermediária · Lição: [Paginação, filtros e ordenação](../../modules/m04/pagination/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Quiz Junior](../junior/README.pt-BR.md) · [Próxima: Quiz Senior](../senior/README.pt-BR.md)
