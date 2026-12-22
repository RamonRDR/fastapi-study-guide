# Opções de campos do Pydantic

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Opções de campos do Pydantic por finalidade, assinatura, exemplo e a lição que ensina o assunto

## Como usar esta página

Cada entrada tem a finalidade, uma assinatura com as opções mais úteis, um exemplo e a lição que ensina o assunto. Os exemplos são completos: copie um para um arquivo e execute-o. Quando nada é impresso, todo `assert` é verdadeiro. Uma função cujo nome começa com `test_` roda com `python -m pytest`.

## ge, gt, le, lt

Limita um número. `ge` e `le` incluem o limite; `gt` e `lt` não.

Assinatura:

```text
Field(ge=..., gt=..., le=..., lt=...)
```

```python
import pytest
from pydantic import BaseModel, Field, ValidationError


class Movement(BaseModel):
    quantity: int = Field(gt=0, le=1000)


assert Movement(quantity=1000).quantity == 1000
with pytest.raises(ValidationError):
    Movement(quantity=0)
```

Lição: [Tipos de campo e restrições](../../modules/m02/field-types-and-constraints/README.pt-BR.md)

## min_length, max_length

Limita o tamanho de um texto ou de uma lista. Um texto só com espaços ainda conta os seus caracteres.

Assinatura:

```text
Field(min_length=..., max_length=...)
```

```python
import pytest
from pydantic import BaseModel, Field, ValidationError


class Product(BaseModel):
    name: str = Field(min_length=1, max_length=80)


assert Product(name=" ").name == " "
with pytest.raises(ValidationError):
    Product(name="")
```

Lição: [Tipos de campo e restrições](../../modules/m02/field-types-and-constraints/README.pt-BR.md)

## pattern

Exige que um texto combine com uma expressão regular. Use `^` e `$`, ou basta uma parte do texto combinar.

Assinatura:

```text
Field(pattern=...)
```

```python
import pytest
from pydantic import BaseModel, Field, ValidationError


class Product(BaseModel):
    sku: str = Field(pattern=r"^[A-Z]{3}-[0-9]{3}$")


assert Product(sku="CBL-001").sku == "CBL-001"
with pytest.raises(ValidationError):
    Product(sku="XCBL-0019")
```

Lição: [Tipos de campo e restrições](../../modules/m02/field-types-and-constraints/README.pt-BR.md)

## default_factory

Cria o valor padrão para cada objeto, chamando uma função. Use-o para a hora atual e para identificadores novos.

Assinatura:

```text
Field(default_factory=...)
```

```python
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class Movement(BaseModel):
    id: UUID = Field(default_factory=uuid4)


assert Movement().id != Movement().id
```

Só nesta referência. Lição relacionada: [Modelos do Pydantic v2](../../modules/m02/pydantic-basics/README.pt-BR.md)

## alias

Usa outro nome no JSON. Com `populate_by_name`, o nome do Python também é aceito.

Assinatura:

```text
Field(alias=...)
```

```python
from pydantic import BaseModel, ConfigDict, Field


class Product(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    min_quantity: int = Field(alias="minQuantity")


assert Product(minQuantity=3) == Product(min_quantity=3)
assert Product(minQuantity=3).model_dump(by_alias=True) == {"minQuantity": 3}
```

Lição: [Serialização, aliases e modo JSON](../../modules/m02/serialization/README.pt-BR.md)

## description, examples

Explica o campo na documentação gerada. Não muda a validação.

Assinatura:

```text
Field(title=..., description=..., examples=...)
```

```python
from pydantic import BaseModel, Field


class Product(BaseModel):
    sku: str = Field(description="Code of the product.", examples=["CBL-001"])


field = Product.model_json_schema()["properties"]["sku"]
assert field["description"] == "Code of the product."
assert field["examples"] == ["CBL-001"]
```

Lição: [Documentando operações](../../modules/m09/documenting-operations/README.pt-BR.md)

## exclude

Deixa o campo fora da saída. Para dados privados, um modelo de saída separado é mais seguro.

Assinatura:

```text
Field(exclude=...)
```

```python
from pydantic import BaseModel, Field


class Product(BaseModel):
    sku: str
    cost_cents: int = Field(exclude=True)


assert Product(sku="CBL-001", cost_cents=700).model_dump() == {"sku": "CBL-001"}
```

Lição: [Serialização, aliases e modo JSON](../../modules/m02/serialization/README.pt-BR.md)

## strict

Recusa valores de outro tipo em vez de convertê-los. Sem ele, o texto "5" vira o número 5.

Assinatura:

```text
Field(strict=...)
```

```python
import pytest
from pydantic import BaseModel, Field, ValidationError


class Loose(BaseModel):
    quantity: int


class Strict(BaseModel):
    quantity: int = Field(strict=True)


assert Loose(quantity="5").quantity == 5
with pytest.raises(ValidationError):
    Strict(quantity="5")
```

Lição: [Modelos do Pydantic v2](../../modules/m02/pydantic-basics/README.pt-BR.md)

## frozen

Impede que o campo mude depois que o objeto é criado.

Assinatura:

```text
Field(frozen=...)
```

```python
import pytest
from pydantic import BaseModel, Field, ValidationError


class Product(BaseModel):
    sku: str = Field(frozen=True)


product = Product(sku="CBL-001")
with pytest.raises(ValidationError):
    product.sku = "CBL-002"
```

Só nesta referência. Lição relacionada: [Modelos do Pydantic v2](../../modules/m02/pydantic-basics/README.pt-BR.md)

## max_digits, decimal_places

Limita os dígitos de um Decimal, que é exato para dinheiro. No JSON, um Decimal vira um texto.

Assinatura:

```text
Field(max_digits=..., decimal_places=...)
```

```python
from decimal import Decimal

import pytest
from pydantic import BaseModel, Field, ValidationError


class Price(BaseModel):
    amount: Decimal = Field(max_digits=8, decimal_places=2)


assert Price(amount="12.90").model_dump_json() == '{"amount":"12.90"}'
with pytest.raises(ValidationError):
    Price(amount="12.905")
```

Lição: [Tipos de campo e restrições](../../modules/m02/field-types-and-constraints/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Parâmetros de path operations](../path-operation-parameters/README.pt-BR.md) · [Próxima: Padrões de dependências](../dependency-patterns/README.pt-BR.md)
