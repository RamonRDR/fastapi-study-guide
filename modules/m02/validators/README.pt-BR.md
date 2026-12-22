# Validadores de campo e de modelo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever validadores de campo e de modelo para regras que os tipos sozinhos não expressam

## Pré-requisitos

[Modelos aninhados e coleções](../nested-models/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Algumas regras não cabem em um tipo: limpar um texto ou comparar dois campos. Para elas você escreve validadores, que são métodos do modelo.

`field_validator` recebe o valor de um campo e precisa retornar o valor que será guardado. Por padrão, ele é executado depois da conferência do tipo, então o valor já tem o tipo certo.

`model_validator(mode="after")` é executado quando todos os campos são válidos e pode compará-los. Ele retorna `self`. Nos dois casos, recuse os dados com `ValueError`; o Pydantic o transforma em erro de validação.

## Exemplos

Uma promoção limpa seu SKU e confere seu período:

O exemplo é o arquivo `inventory-service/steps/m02/examples/validators.py`:

```python
from datetime import date

from fastapi import FastAPI
from pydantic import BaseModel, field_validator, model_validator

app = FastAPI(title="Validators")


class Promotion(BaseModel):
    sku: str
    starts: date
    ends: date

    @field_validator("sku")
    @classmethod
    def normalize_sku(cls, value: str) -> str:
        value = value.strip().upper()
        if "-" not in value:
            raise ValueError("the SKU needs a hyphen")
        return value

    @model_validator(mode="after")
    def check_period(self):
        if self.ends < self.starts:
            raise ValueError("ends must not be before starts")
        return self


@app.post("/promotions")
def create_promotion(promotion: Promotion):
    return promotion
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/promotion.json`:

```json
{
  "sku": " cbl-001 ",
  "starts": "2026-03-01",
  "ends": "2026-03-31"
}
```

O corpo da requisição está no arquivo `inventory-service/steps/m02/requests/promotion-bad.json`:

```json
{
  "sku": "CBL-001",
  "starts": "2026-03-31",
  "ends": "2026-03-01"
}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn validators:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -X POST http://127.0.0.1:8000/promotions -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/promotion.json"
curl -i -X POST http://127.0.0.1:8000/promotions -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/promotion-bad.json"
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
{"sku":"CBL-001","starts":"2026-03-01","ends":"2026-03-31"}

422 application/json
{"detail":[{"type":"value_error","loc":["body"],"msg":"Value error, ends must not be before starts","input":{"sku":"CBL-001","starts":"2026-03-31","ends":"2026-03-01"},"ctx":{"error":{}}}]}
```

O SKU chegou com espaços e letras minúsculas e saiu normalizado. Na segunda resposta, `loc` é só body, porque o erro é do modelo inteiro e não de um campo.

## Erros comuns

Esquecer de retornar o valor: o campo vira None. Lançar HTTPException dentro de um modelo: o modelo não deve conhecer HTTP, então lance ValueError. Consultar um banco de dados em um validador: deixe ali só regras que dependem dos próprios dados.

## Segurança

A mensagem do seu ValueError vai para o cliente. Escreva o que há de errado com os dados, sem detalhes internos.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m02/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Adicione a `NewProduct` um `field_validator` para o nome que remove espaços extras, com `" ".join(value.split())`, e recusa um nome que fique em branco. Teste com um nome feito só de espaços.

## Resumo

Um campo: `field_validator`. Vários campos juntos: `model_validator`. Para recusar: `ValueError`.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Modelos aninhados e coleções](../nested-models/README.pt-BR.md) · [Próxima: Modelos separados de entrada e saída](../input-output-models/README.pt-BR.md)
