# Hash de senhas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Guardar senhas apenas como hashes com salt e verificá-las em tempo constante

## Pré-requisitos

[Fundamentos de segurança para APIs](../security-fundamentals/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma senha nunca deve ser guardada. Guarde o hash dela: um valor calculado a partir da senha que não permite o caminho de volta. No login, a biblioteca calcula de novo e compara.

Hashes rápidos, como SHA-256, são ruins para senhas, porque um atacante com a tabela testa bilhões de tentativas. O Argon2 é lento e usa memória de propósito. Ele também coloca um salt, um valor aleatório, em cada hash, então senhas iguais têm hashes diferentes.

`PasswordHash.recommended()`, do pwdlib, usa Argon2id. `hash` cria o texto a guardar, que já inclui os parâmetros e o salt, e `verify` compara em tempo constante.

## Exemplos

O exemplo cadastra um usuário na memória e confere senhas:

O exemplo é o arquivo `inventory-service/steps/m06/examples/password_hashing.py`:

```python
from fastapi import FastAPI, HTTPException
from pwdlib import PasswordHash
from pydantic import BaseModel, Field, SecretStr

app = FastAPI(title="Password hashing")
password_hash = PasswordHash.recommended()
DUMMY_HASH = password_hash.hash("nobody has this password")
hashes: dict[str, str] = {}


class Credentials(BaseModel):
    username: str = Field(pattern=r"^[a-z]{3,20}$")
    password: SecretStr = Field(min_length=12, max_length=128)


@app.post("/users", status_code=201)
def register(data: Credentials):
    if data.username in hashes:
        raise HTTPException(409, "This name is taken.")
    hashes[data.username] = password_hash.hash(data.password.get_secret_value())
    return {"username": data.username}


@app.post("/password-checks")
def check(data: Credentials):
    stored = hashes.get(data.username, DUMMY_HASH)
    valid = password_hash.verify(data.password.get_secret_value(), stored)
    return {"valid": valid and data.username in hashes}


@app.get("/hash-facts")
def hash_facts():
    first, second = password_hash.hash("same password"), password_hash.hash("same password")
    return {
        "algorithm": first.split("$")[1],
        "parameters": first.split("$")[3],
        "equalHashes": first == second,
        "bothVerify": password_hash.verify("same password", first) and password_hash.verify("same password", second),
    }
```

O arquivo da requisição é `inventory-service/steps/m06/requests/register.json`:

```json
{
  "username": "carla",
  "password": "practice-password-carla"
}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn password_hashing:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/register.json"
curl -X POST http://127.0.0.1:8000/password-checks -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/register.json"
curl -X POST http://127.0.0.1:8000/password-checks -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/wrong-password.json"
curl -i -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/short-password.json"
curl http://127.0.0.1:8000/hash-facts
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
201 application/json
{"username":"carla"}

200 application/json
{"valid":true}

200 application/json
{"valid":false}

422 application/json
{"detail":[{"type":"too_short","loc":["body","password"],"msg":"Value should have at least 12 items after validation, not 5","input":"short","ctx":{"field_type":"Value","min_length":12,"actual_length":5}}]}

200 application/json
{"algorithm":"argon2id","parameters":"m=65536,t=3,p=4","equalHashes":false,"bothVerify":true}
```

A senha certa foi aceita e a errada não. A última resposta mostra os parâmetros dentro do hash e o efeito do salt: dois hashes da mesma senha são diferentes, e os dois são verificados.

## Erros comuns

Comparar hashes com `==` depois de calcular de novo: o salt muda, então eles nunca coincidem; use `verify`. Cortar a senha ou recusar símbolos: aceite senhas longas, com um limite alto só para evitar abuso. Responder mais rápido quando o usuário não existe: o exemplo verifica um hash fictício para gastar o mesmo tempo.

## Segurança

Observe a resposta 422: a validação devolveu a senha recusada em `input`. Ela volta só para quem a enviou, mas não pode chegar aos seus logs, então não registre corpos de requisição nem erros de validação dessas rotas. Use senhas inventadas nesta prática, nunca uma das suas.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m06/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Crie `users.py` na pasta start com uma classe `User` (`username`, `role`, `hashed_password`, `disabled`) e dois usuários fictícios. Crie os hashes uma vez com `PasswordHash.recommended().hash` no console do Python e cole só os hashes no arquivo. Escreva `authenticate(username, password)`, que retorna o usuário ou `None`.

## Resumo

Guarde só hashes lentos e com salt, e deixe a biblioteca verificá-los.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Fundamentos de segurança para APIs](../security-fundamentals/README.pt-BR.md) · [Próxima: O fluxo OAuth2 password](../oauth2-password-flow/README.pt-BR.md)
