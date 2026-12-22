# Emitindo e validando tokens

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Emitir tokens assinados e com expiração e rejeitar tokens inválidos ou expirados com 401

## Pré-requisitos

[O fluxo OAuth2 password](../oauth2-password-flow/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Um JWT leva os próprios dados. Ele tem três partes separadas por pontos: header, claims e assinatura. O servidor assina com uma chave secreta e depois só confere a assinatura, sem procurar o token em uma tabela.

As claims usadas aqui têm nomes registrados: `sub` é o usuário, `iat` o momento da criação e `exp` o momento em que ele expira. O PyJWT recusa sozinho um token expirado.

Na leitura, diga quais algoritmos são aceitos e quais claims são obrigatórias. Toda falha vira o mesmo 401. Use durações curtas, como 15 minutos, porque um token assinado continua válido até expirar.

## Exemplos

O exemplo emite um token válido e um que já está expirado:

Nos comandos, troque a palavra TOKEN pelo valor de `access_token` do último login.

O exemplo é o arquivo `inventory-service/steps/m06/examples/tokens.py`:

```python
import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.security import OAuth2PasswordBearer

app = FastAPI(title="Tokens")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="demo-tokens")
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
ALGORITHM = "HS256"


def create_token(username: str, lifetime: timedelta) -> str:
    now = datetime.now(timezone.utc)
    return jwt.encode({"sub": username, "iat": now, "exp": now + lifetime}, SECRET_KEY, algorithm=ALGORITHM)


def read_token(token: Annotated[str, Depends(oauth2_scheme)]) -> dict:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM], options={"require": ["sub", "exp"]})
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": "Bearer"}) from None


# Only for this example: it gives a token to anybody, even one that has already expired.
@app.post("/demo-tokens")
def issue_demo_token(seconds: Annotated[int, Query(ge=-60, le=900)] = 900):
    return {"access_token": create_token("ana", timedelta(seconds=seconds)), "token_type": "bearer"}


@app.get("/claims")
def read_claims(claims: Annotated[dict, Depends(read_token)]):
    return {"sub": claims["sub"], "lifetimeSeconds": claims["exp"] - claims["iat"]}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn tokens:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -X POST http://127.0.0.1:8000/demo-tokens
curl http://127.0.0.1:8000/claims -H "Authorization: Bearer TOKEN"
curl -i http://127.0.0.1:8000/claims -H "Authorization: Bearer not-a-token"
curl -X POST "http://127.0.0.1:8000/demo-tokens?seconds=-60"
curl -i http://127.0.0.1:8000/claims -H "Authorization: Bearer TOKEN"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"access_token":"TOKEN","token_type":"bearer"}

200 application/json
{"sub":"ana","lifetimeSeconds":900}

401 application/json
www-authenticate: Bearer
{"detail":"Invalid or expired token."}

200 application/json
{"access_token":"TOKEN","token_type":"bearer"}

401 application/json
www-authenticate: Bearer
{"detail":"Invalid or expired token."}
```

O primeiro token foi aceito e dura 900 segundos. O texto inventado e o token expirado receberam o mesmo 401, sem detalhes sobre o motivo.

O seu token é um texto longo, diferente a cada login; aqui a palavra TOKEN está no lugar dele.

## Erros comuns

Colocar senha ou dados pessoais nas claims: o token é assinado, não criptografado, e qualquer um o lê. Ler com `verify_signature` desligado: qualquer token passa. Não fixar `algorithms`: o token escolheria como é verificado. Todos os tokens falhando depois de reiniciar: sem a variável, a chave é nova a cada vez.

## Segurança

A chave nunca vai para o código. O exemplo lê `PRACTICE_SECRET_KEY` e, sem ela, cria uma chave aleatória que dura enquanto o servidor roda. Este comando cria uma; o HS256 precisa de pelo menos 32 bytes:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m06/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Troque o dicionário de tokens por JWT: crie `security.py` com uma função que emite o token por 15 minutos e outra que o lê. Pegue a chave de `INVENTORY_SECRET_KEY` e recuse iniciar com uma chave curta. Mude uma letra no meio do seu token e confirme o 401.

## Resumo

Assine, defina a expiração, fixe o algoritmo e responda a toda falha do mesmo jeito.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O fluxo OAuth2 password](../oauth2-password-flow/README.pt-BR.md) · [Próxima: A dependência do usuário atual](../current-user/README.pt-BR.md)
