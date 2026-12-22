# O fluxo OAuth2 password

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Implementar o fluxo OAuth2 password com OAuth2PasswordBearer e um endpoint de token

## Pré-requisitos

[Hash de senhas](../password-hashing/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

No fluxo password, o cliente envia o nome e a senha uma vez, para um endpoint de token, e recebe um access token. As próximas requisições levam só o token, no header `Authorization: Bearer`.

`OAuth2PasswordRequestForm` lê o login. O padrão exige um formulário, não JSON, com os campos `username` e `password`; o pacote python-multipart o lê. A resposta precisa de `access_token` e `token_type`.

`OAuth2PasswordBearer` pega o token do header e responde 401 quando ele falta. `tokenUrl` só informa à documentação onde fazer login e faz o botão Authorize aparecer em `/docs`.

## Exemplos

O token deste exemplo é um texto aleatório que o servidor lembra:

Nos comandos, troque a palavra TOKEN pelo valor de `access_token` do último login.

O exemplo é o arquivo `inventory-service/steps/m06/examples/oauth2_password_flow.py`:

```python
import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from users import authenticate

app = FastAPI(title="OAuth2 password flow")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
sessions: dict[str, str] = {}


@app.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], response: Response):
    user = authenticate(form.username, form.password)
    if user is None:
        raise HTTPException(401, "Incorrect username or password.", headers={"WWW-Authenticate": "Bearer"})
    token = secrets.token_urlsafe(32)
    sessions[token] = user.username
    response.headers["Cache-Control"] = "no-store"
    return {"access_token": token, "token_type": "bearer"}


@app.get("/me")
def read_me(token: Annotated[str, Depends(oauth2_scheme)]):
    if token not in sessions:
        raise HTTPException(401, "Invalid token.", headers={"WWW-Authenticate": "Bearer"})
    return {"username": sessions[token]}
```

`inventory-service/steps/m06/examples/users.py`:

```python
from dataclasses import dataclass

from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()
DUMMY_HASH = password_hash.hash("nobody has this password")


@dataclass
class User:
    username: str
    role: str
    hashed_password: str
    disabled: bool = False


# Fictional people. Their passwords are in the requests folder, only for this practice.
users = {
    "ana": User("ana", "manager",
                "$argon2id$v=19$m=65536,t=3,p=4$1gc54yRSmWW6fkQc5cY5IQ$lHrloqu71hODRNMXz3+jK5mHPR8BWjHO8m9H/0U9S3w"),
    "bruno": User("bruno", "viewer",
                  "$argon2id$v=19$m=65536,t=3,p=4$ZgLfyD2z8+Zb8ZxeWEaozg$an4+mZCl8UxU+I0WM8tNY4nCJADIVSkyBwiVvP5h8uo"),
}


def authenticate(username: str, password: str) -> User | None:
    user = users.get(username)
    valid = password_hash.verify(password, user.hashed_password if user else DUMMY_HASH)
    return user if user and valid and not user.disabled else None
```

O arquivo da requisição é `inventory-service/steps/m06/requests/login-ana.txt`:

```text
grant_type=password&username=ana&password=practice-password-ana&scope=stock:read%20stock:write
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn oauth2_password_flow:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i http://127.0.0.1:8000/me
curl -i -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-wrong.txt"
curl -i -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-ana.txt"
curl http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
401 application/json
www-authenticate: Bearer
{"detail":"Not authenticated"}

401 application/json
www-authenticate: Bearer
{"detail":"Incorrect username or password."}

200 application/json
cache-control: no-store
{"access_token":"TOKEN","token_type":"bearer"}

200 application/json
{"username":"ana"}
```

O token ausente e a senha errada receberam 401 com `WWW-Authenticate: Bearer`. O login retornou o token e, com ele, o servidor soube quem estava chamando.

O seu token é um texto longo, diferente a cada login; aqui a palavra TOKEN está no lugar dele.

## Erros comuns

Enviar JSON ao endpoint de token: a resposta é 422, porque falta o formulário. Instalar o FastAPI sem o python-multipart: a aplicação não inicia. Dizer qual parte estava errada, o nome ou a senha: isso confirma quais usuários existem.

## Segurança

A resposta do login tem `Cache-Control: no-store`, para que nenhum cache guarde o token. Este fluxo é simples e bom para aprender, mas o guia de segurança atual do OAuth, a RFC 9700, diz para não usá-lo, porque o cliente vê a senha. Em um produto novo, prefira o fluxo authorization code com PKCE e um provedor de identidade.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m06/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Adicione POST /token com `OAuth2PasswordRequestForm` e a sua função `authenticate`, e GET /me, que retorna o nome. Por enquanto, guarde os tokens em um dicionário. Teste o login em `/docs` com o botão Authorize.

## Resumo

A senha viaja uma vez; depois disso, o token identifica o cliente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Hash de senhas](../password-hashing/README.pt-BR.md) · [Próxima: Emitindo e validando tokens](../tokens/README.pt-BR.md)
