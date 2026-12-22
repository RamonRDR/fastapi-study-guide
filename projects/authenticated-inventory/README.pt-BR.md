# Authenticated Inventory

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Proteger o Inventory Service com senhas em hash, tokens e scopes

## Pré-requisitos

[Scopes e autorização por papéis](../../modules/m06/scopes-and-roles/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório. Nível recomendado: Pleno.

## Cenário

Hoje, qualquer pessoa que alcança a API pode mudar o estoque. A loja tem duas pessoas: Ana, gerente, lê e muda; Bruno, visualizador, só lê.

## Instruções

Trabalhe na pasta `projects/authenticated-inventory/start`. O arquivo `test_project.py` é fixo: não o mude.

1. Leia `start/users.py`. Ele tem as pessoas fictícias e só os hashes das senhas. As senhas de prática são `practice-password-ana` e `practice-password-bruno`.
2. Crie `POST /token` com o formulário de senha do OAuth2. Senha errada e usuário desconhecido recebem o mesmo 401.
3. Devolva um token assinado que vale por no máximo uma hora, com a pessoa em `sub`, e responda com `Cache-Control: no-store`.
4. Dê a cada papel os seus scopes: `stock:read` para quem visualiza e também `stock:write` para quem gerencia. Um login nunca dá mais do que o papel permite.
5. Proteja `GET /stock` e `PUT /stock/{sku}`. Sem um token válido, a resposta é 401 com `WWW-Authenticate`; sem o scope, 403.
6. Confira a pessoa em cada requisição, para que alguém desativado perca o acesso na hora.
7. Leia a chave de assinatura de `INVENTORY_SECRET_KEY` e gere uma aleatória quando ela não estiver definida.

## Resultados esperados

Antes do trabalho, os testes fixos terminam com este resumo:

```text
10 failed
```

Nenhum teste passa no começo: ainda não há login, e as rotas estão abertas.

Quando o projeto estiver pronto, todos passam. A solução de referência termina com este resumo:

```text
10 passed
```

## Validação

Rode os testes fixos do seu trabalho na pasta do repositório, depois de cada passo:

```bash
python -m pytest -q projects/authenticated-inventory/start
```

Use também o botão Authorize do `/docs` com cada pessoa e compare o que elas podem fazer.

Olhe `projects/authenticated-inventory/solution` só depois de terminar. É uma resposta possível, não a única. Para rodar os testes dela:

```bash
python -m pytest -q projects/authenticated-inventory/solution
```

## Rubrica

Avalie o seu próprio trabalho. Dê os pontos completos só quando puder mostrar a evidência. A partir de 80 pontos, com todos os testes fixos passando, o projeto está pronto.

| Critério | Pontos |
|---|---:|
| Todos os testes fixos passam, sem mudanças nos arquivos fixos | 40 |
| A chave nunca está no código, e uma chave curta é recusada | 15 |
| As respostas não dizem se um usuário existe | 15 |
| A permissão é conferida no servidor em cada rota, e é fácil proteger rotas novas | 15 |
| Nada privado está no token nem nos logs | 15 |

## Segurança

As pessoas, senhas e hashes são fictícias e públicas: nunca as use em outro lugar. Um sistema real também precisa de HTTPS e de um limite de tentativas de login.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Persistent Catalog with SQLite](../persistent-catalog-sqlite/README.pt-BR.md) · [Próximo: Migrations & Data Evolution](../migrations-data-evolution/README.pt-BR.md)
