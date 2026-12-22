# API keys e headers de segurança

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aceitar API keys com segurança e adicionar headers de segurança às respostas

## Pré-requisitos

[Scopes e autorização por papéis](../scopes-and-roles/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma máquina, como uma impressora de etiquetas, não tem senha para digitar. Ela usa uma API key: um texto longo e aleatório, enviado em um header. A chave identifica um programa, não uma pessoa, e cada cliente tem a sua.

O servidor guarda só o hash da chave. Aqui o SHA-256 basta, porque uma chave aleatória de 32 bytes não pode ser adivinhada, diferente de uma senha. `compare_digest` compara em tempo constante.

Headers de segurança orientam o cliente. `X-Content-Type-Options: nosniff` impede que o navegador adivinhe outro tipo, e `Cache-Control: no-store` impede cópias de respostas privadas. Um middleware os adiciona a toda resposta.

## Exemplos

Uma rota exige a chave, e todas recebem os headers:

O exemplo é o arquivo `inventory-service/steps/m06/examples/api_keys_and_security_headers.py`:

```python
import hashlib
import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.security import APIKeyHeader

app = FastAPI(title="API keys and security headers")
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)
# Only the hash of each key is stored. The fictional key itself is in the requests folder.
KEY_HASHES = {"label-printer": "0487a1aebeb3cbf2b172da68e7af134d131f98cabafca2ec3d820cd246970a67"}


@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Cache-Control"] = "no-store"
    return response


def get_client(key: Annotated[str | None, Depends(api_key_header)]) -> str:
    received = hashlib.sha256((key or "").encode()).hexdigest()
    for name, stored in KEY_HASHES.items():
        if secrets.compare_digest(received, stored):
            return name
    raise HTTPException(401, "Missing or invalid API key.", headers={"WWW-Authenticate": "APIKey"})


@app.get("/labels/{sku}")
def read_label(sku: str, client: Annotated[str, Depends(get_client)]):
    return {"sku": sku, "client": client}


@app.get("/health")
def health():
    return {"status": "ok"}
```

O arquivo da requisição é `inventory-service/steps/m06/requests/api-key.txt`:

```text
X-API-Key: practice-key-label-printer
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn api_keys_and_security_headers:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i http://127.0.0.1:8000/labels/CBL-001
curl -i http://127.0.0.1:8000/labels/CBL-001 -H "@inventory-service/steps/m06/requests/api-key.txt"
curl -i http://127.0.0.1:8000/health
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
401 application/json
www-authenticate: APIKey
x-content-type-options: nosniff
cache-control: no-store
{"detail":"Missing or invalid API key."}

200 application/json
x-content-type-options: nosniff
cache-control: no-store
{"sku":"CBL-001","client":"label-printer"}

200 application/json
x-content-type-options: nosniff
cache-control: no-store
{"status":"ok"}
```

Sem a chave, 401. Com ela, o servidor reconheceu o cliente pelo nome. As três respostas têm os headers, inclusive o erro.

## Erros comuns

Aceitar a chave na URL: ela fica em logs e no histórico. Uma chave para todos os clientes: não é possível revogar só uma. Uma chave sem conteúdo aleatório, como um nome com um ano: ela pode ser adivinhada, e o hash rápido deixa de protegê-la.

## Segurança

A chave na pasta requests é fictícia e só para esta prática; por isso é um texto legível e está no repositório. Crie uma real com `secrets.token_urlsafe(32)`, mostre-a uma vez e guarde-a fora do código. Com HTTPS, envie também `Strict-Transport-Security`, normalmente no proxy.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m06/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Proteja GET /labels/{sku} com uma API key para a impressora de etiquetas. Guarde só o hash. Adicione um middleware com os dois headers e confirme com `curl -i` que um 404 também os tem.

## Resumo

Uma chave aleatória por cliente, guardada como hash, e headers de segurança em toda resposta.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Scopes e autorização por papéis](../scopes-and-roles/README.pt-BR.md) · [Próxima: Configuração de CORS](../cors/README.pt-BR.md)
