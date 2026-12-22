# Pydantic Field Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Pydantic Field Options category by purpose, signature, example and the lesson that teaches it

## How to use this page

Each entry has its purpose, a signature with the most useful options, an example and the lesson that teaches it. The examples are complete: copy one to a file and run it. When nothing is printed, every `assert` is true. A function whose name starts with `test_` runs with `python -m pytest`.

## ge, gt, le, lt

Limits a number. `ge` and `le` include the limit; `gt` and `lt` do not.

Signature:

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

Lesson: [Field Types and Constraints](../../modules/m02/field-types-and-constraints/README.md)

## min_length, max_length

Limits the size of a text or of a list. A text with only spaces still counts its characters.

Signature:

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

Lesson: [Field Types and Constraints](../../modules/m02/field-types-and-constraints/README.md)

## pattern

Requires a text to match a regular expression. Use `^` and `$`, or a part of the text is enough to match.

Signature:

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

Lesson: [Field Types and Constraints](../../modules/m02/field-types-and-constraints/README.md)

## default_factory

Creates the default value for each object, by calling a function. Use it for the current time and for new identifiers.

Signature:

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

Only in this reference. Related lesson: [Pydantic v2 Models](../../modules/m02/pydantic-basics/README.md)

## alias

Uses another name in the JSON. With `populate_by_name`, the Python name is accepted too.

Signature:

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

Lesson: [Serialization, Aliases and JSON Mode](../../modules/m02/serialization/README.md)

## description, examples

Explains the field in the generated documentation. It does not change the validation.

Signature:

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

Lesson: [Documenting Operations](../../modules/m09/documenting-operations/README.md)

## exclude

Leaves the field out of the output. For private data, a separate output model is safer.

Signature:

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

Lesson: [Serialization, Aliases and JSON Mode](../../modules/m02/serialization/README.md)

## strict

Refuses values of another type instead of converting them. Without it, the text "5" becomes the number 5.

Signature:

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

Lesson: [Pydantic v2 Models](../../modules/m02/pydantic-basics/README.md)

## frozen

Stops the field from changing after the object is created.

Signature:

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

Only in this reference. Related lesson: [Pydantic v2 Models](../../modules/m02/pydantic-basics/README.md)

## max_digits, decimal_places

Limits the digits of a Decimal, which is exact for money. In JSON, a Decimal becomes a text.

Signature:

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

Lesson: [Field Types and Constraints](../../modules/m02/field-types-and-constraints/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Path Operation Parameters](../path-operation-parameters/README.md) · [Next: Dependency Patterns](../dependency-patterns/README.md)
