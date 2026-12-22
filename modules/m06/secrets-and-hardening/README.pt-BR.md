# Segredos, limites de taxa e hardening

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Manter segredos fora do código, limitar requisições abusivas e revisar um checklist de hardening

## Pré-requisitos

[Configuração de CORS](../cors/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Hardening significa remover o que não é necessário e limitar o resto. Segredos vêm de variáveis de ambiente ou de um gerenciador de segredos, nunca do código ou do Git. `SecretStr` evita uma impressão acidental, porque mostra só asteriscos.

Um limite de taxa atrasa quem tenta senhas. O exemplo conta requisições por cliente em uma janela de 60 segundos e responde 429 com `Retry-After`, que diz quanto esperar.

Um checklist antes de publicar:

- HTTPS na frente da aplicação, e um usuário sem direitos de administrador a executando.
- Toda rota com a sua regra, e testes para 401 e 403.
- Segredos fora do código, com um plano para trocá-los.
- Limites para tentativas de login, tamanho do corpo e tamanho da página.
- Erros sem detalhes internos, e logs sem senhas ou tokens.
- Dependências com versões fixas, atualizadas quando sai uma correção.
- A documentação em `/docs` fechada quando a API não é pública.

## Exemplos

O exemplo esconde a chave, remove a documentação e limita as tentativas:

O exemplo é o arquivo `inventory-service/steps/m06/examples/secrets_and_hardening.py`:

```python
import os
import secrets
import time
from threading import Lock
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request
from pydantic import SecretStr

# None removes /docs, /redoc and /openapi.json.
app = FastAPI(title="Secrets and hardening", openapi_url=None)
SECRET_KEY = SecretStr(os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32))
LIMIT, WINDOW = 3, 60
lock = Lock()
windows: dict[str, tuple[float, int]] = {}


def limit_requests(request: Request):
    client, now = request.client.host, time.monotonic()
    with lock:
        for name in [name for name, (start, _) in windows.items() if now - start >= WINDOW]:
            del windows[name]
        start, count = windows.get(client, (now, 0))
        windows[client] = (start, count + 1)
    if count >= LIMIT:
        raise HTTPException(429, "Too many requests.", headers={"Retry-After": str(WINDOW)})


@app.get("/configuration")
def configuration():
    return {"secretKey": str(SECRET_KEY), "longEnough": len(SECRET_KEY.get_secret_value()) >= 32}


@app.post("/login-attempts", dependencies=[Depends(limit_requests)])
def attempt():
    return {"accepted": True}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn secrets_and_hardening:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/configuration
curl -i http://127.0.0.1:8000/docs
curl -X POST http://127.0.0.1:8000/login-attempts
curl -X POST http://127.0.0.1:8000/login-attempts
curl -X POST http://127.0.0.1:8000/login-attempts
curl -i -X POST http://127.0.0.1:8000/login-attempts
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"secretKey":"**********","longEnough":true}

404 application/json
{"detail":"Not Found"}

200 application/json
{"accepted":true}

200 application/json
{"accepted":true}

200 application/json
{"accepted":true}

429 application/json
retry-after: 60
{"detail":"Too many requests."}
```

A chave existe e não foi mostrada. `/docs` responde 404. As três primeiras tentativas passaram e a quarta recebeu 429. Depois de 60 segundos a contagem recomeça.

## Erros comuns

Apagar um segredo em um novo commit: ele continua no histórico, então troque o segredo. Um limite na memória com vários workers: cada processo conta sozinho; use um armazenamento compartilhado, como o Redis, ou o limite do proxy. Todos os clientes com o mesmo endereço: atrás de um proxy, configure qual é confiável para informar a origem, e nunca confie em `X-Forwarded-For` de qualquer um.

## Segurança

Um limite por endereço atrasa um atacante, não um ataque distribuído, e pode bloquear pessoas que dividem uma rede. Combine-o com senhas longas, monitoramento e um segundo fator. Nunca teste limites ou ataques em um sistema que não é seu.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m06/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Limite POST /token a 5 tentativas por minuto. Depois compare a sua lista da primeira atividade com as rotas: cada uma precisa ter a sua regra.

Nos comandos, troque a palavra TOKEN pelo valor de `access_token` do último login.

Para comparar com a referência, pare o seu servidor e execute a solução:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/solution --host 127.0.0.1 --port 8000
```

Envie estas requisições:

```bash
curl -i http://127.0.0.1:8000/products
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-bruno.txt"
curl http://127.0.0.1:8000/products -H "Authorization: Bearer TOKEN"
curl -i -X PUT http://127.0.0.1:8000/products/CBL-001/stock -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/stock.json"
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-ana.txt"
curl -X PUT http://127.0.0.1:8000/products/CBL-001/stock -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/stock.json"
curl http://127.0.0.1:8000/labels/LMP-001 -H "@inventory-service/steps/m06/requests/api-key.txt"
curl -i http://127.0.0.1:8000/health -H "Origin: http://127.0.0.1:5500"
```

As respostas, na ordem:

```text
401 application/json
www-authenticate: Bearer
{"detail":"Not authenticated"}

200 application/json
{"access_token":"TOKEN","token_type":"bearer","scope":"stock:read"}

200 application/json
[{"sku":"CBL-001","name":"USB-C cable 1 m","quantity":120},{"sku":"LMP-001","name":"Desk lamp","quantity":25}]

403 application/json
{"detail":"Not enough permissions."}

200 application/json
{"access_token":"TOKEN","token_type":"bearer","scope":"stock:read stock:write"}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","quantity":80}

200 application/json
{"sku":"LMP-001","name":"Desk lamp","quantity":25}

200 application/json
access-control-allow-origin: http://127.0.0.1:5500
x-content-type-options: nosniff
{"status":"ok"}
```

## Resumo

Segredos fora do código, limites em toda entrada e um checklist antes de publicar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Configuração de CORS](../cors/README.pt-BR.md)
