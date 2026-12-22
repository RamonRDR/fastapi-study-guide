# Configurações e variáveis de ambiente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Carregar configurações tipadas de variáveis de ambiente sem versionar segredos

## Pré-requisitos

[Organizando com APIRouter](../routers/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

O que muda entre o seu computador e um servidor não deve ficar no código: nomes, limites, endereços e chaves. O lugar comum são as variáveis de ambiente, que são sempre texto.

Um modelo do Pydantic transforma esse texto em valores tipados e recusa uma configuração ruim. `lru_cache` lê o ambiente uma vez só, e `Depends(get_settings)` permite que os testes usem outros valores.

`SecretStr` esconde o valor quando ele é impresso. Existe também o pacote pydantic-settings, que faz essa leitura por você; este guia usa só os pacotes instalados, para que o mecanismo fique visível.

## Exemplos

As configurações têm valores padrão, um limite e uma chave que nunca aparece:

O exemplo é o arquivo `inventory-service/steps/m03/examples/settings.py`:

```python
import os
from functools import lru_cache
from typing import Annotated

from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field, SecretStr

app = FastAPI(title="Settings")


class Settings(BaseModel):
    service_name: str = "Inventory Service"
    page_size: int = Field(default=10, ge=1, le=50)
    supplier_key: SecretStr = SecretStr("not-configured")


@lru_cache
def get_settings() -> Settings:
    prefix = "INVENTORY_"
    names = Settings.model_fields
    values = {name: os.environ[prefix + name.upper()] for name in names if prefix + name.upper() in os.environ}
    return Settings.model_validate(values)


@app.get("/settings")
def read_settings(settings: Annotated[Settings, Depends(get_settings)]):
    return {"serviceName": settings.service_name, "pageSize": settings.page_size,
            "supplierKey": str(settings.supplier_key)}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn settings:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl http://127.0.0.1:8000/settings
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"serviceName":"Inventory Service","pageSize":10,"supplierKey":"**********"}
```

Sem nenhuma variável, valem os padrões. Pare o servidor, defina uma variável e inicie-o de novo no mesmo terminal; `pageSize` vira 25. No macOS ou no Linux:

```bash
export INVENTORY_PAGE_SIZE=25
```

No Windows PowerShell:

```powershell
$env:INVENTORY_PAGE_SIZE = "25"
```

Com 500, a configuração é recusada, porque o limite é 50.

## Erros comuns

Mudar a variável com o servidor rodando: o valor já foi lido, então reinicie. Definir em um terminal e executar em outro: cada terminal tem seu próprio ambiente. Ler `os.environ` em vários arquivos: ninguém mais sabe quais configurações existem.

## Segurança

Nunca versione uma chave real, nem em um exemplo ou valor padrão. Um arquivo `.env` com valores reais deve estar no `.gitignore`. Se uma chave foi publicada, apagar a linha não basta: troque a chave.

## Atividade guiada

Trabalhe na pasta `inventory-service/steps/m03/start/inventory`, que você criou na atividade da lição sobre routers. Execute a aplicação com este comando e reinicie-a depois de cada mudança:

```bash
python -m uvicorn inventory.main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Crie `settings.py` com `service_name` e `page_size`, use o nome no título da aplicação e `page_size` como padrão de `limit`. Neste exemplo, um valor ruim só aparece na primeira requisição; chamando `get_settings()` em `main.py`, ele impede o serviço de iniciar, o que é melhor.

## Resumo

Leia o ambiente em um lugar só, valide com um modelo e mantenha segredos fora do repositório.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Organizando com APIRouter](../routers/README.pt-BR.md) · [Próxima: Lifespan: inicialização e encerramento](../lifespan/README.pt-BR.md)
