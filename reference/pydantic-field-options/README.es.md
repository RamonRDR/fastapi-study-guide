# Opciones de campos de Pydantic

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Opciones de campos de Pydantic por finalidad, firma, ejemplo y la lección que enseña el tema

## Cómo usar esta página

Cada entrada tiene la finalidad, una firma con las opciones más útiles, un ejemplo y la lección que enseña el tema. Los ejemplos son completos: copia uno a un archivo y ejecútalo. Cuando no se imprime nada, todo `assert` es verdadero. Una función cuyo nombre empieza con `test_` se ejecuta con `python -m pytest`.

## ge, gt, le, lt

Limita un número. `ge` y `le` incluyen el límite; `gt` y `lt` no.

Firma:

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

Lección: [Tipos de campo y restricciones](../../modules/m02/field-types-and-constraints/README.es.md)

## min_length, max_length

Limita el tamaño de un texto o de una lista. Un texto solo con espacios sigue contando sus caracteres.

Firma:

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

Lección: [Tipos de campo y restricciones](../../modules/m02/field-types-and-constraints/README.es.md)

## pattern

Exige que un texto coincida con una expresión regular. Usa `^` y `$`, o basta con que coincida una parte del texto.

Firma:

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

Lección: [Tipos de campo y restricciones](../../modules/m02/field-types-and-constraints/README.es.md)

## default_factory

Crea el valor predeterminado para cada objeto, llamando a una función. Úsalo para la hora actual y para identificadores nuevos.

Firma:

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

Solo en esta referencia. Lección relacionada: [Modelos de Pydantic v2](../../modules/m02/pydantic-basics/README.es.md)

## alias

Usa otro nombre en el JSON. Con `populate_by_name`, el nombre de Python también se acepta.

Firma:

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

Lección: [Serialización, alias y modo JSON](../../modules/m02/serialization/README.es.md)

## description, examples

Explica el campo en la documentación generada. No cambia la validación.

Firma:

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

Lección: [Documentar operaciones](../../modules/m09/documenting-operations/README.es.md)

## exclude

Deja el campo fuera de la salida. Para datos privados, un modelo de salida separado es más seguro.

Firma:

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

Lección: [Serialización, alias y modo JSON](../../modules/m02/serialization/README.es.md)

## strict

Rechaza valores de otro tipo en lugar de convertirlos. Sin él, el texto "5" se convierte en el número 5.

Firma:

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

Lección: [Modelos de Pydantic v2](../../modules/m02/pydantic-basics/README.es.md)

## frozen

Impide que el campo cambie después de crear el objeto.

Firma:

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

Solo en esta referencia. Lección relacionada: [Modelos de Pydantic v2](../../modules/m02/pydantic-basics/README.es.md)

## max_digits, decimal_places

Limita los dígitos de un Decimal, que es exacto para dinero. En JSON, un Decimal se convierte en un texto.

Firma:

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

Lección: [Tipos de campo y restricciones](../../modules/m02/field-types-and-constraints/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Parámetros de path operations](../path-operation-parameters/README.es.md) · [Siguiente: Patrones de dependencias](../dependency-patterns/README.es.md)
