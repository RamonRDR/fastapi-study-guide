# Settings and Environment Variables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Load typed settings from environment variables without committing secrets

## Prerequisites

[Organizing with APIRouter](../routers/README.md), with the environment active and the terminal in the repository folder.

## Concepts

What changes between your computer and a server should not be in the code: names, limits, addresses and keys. The usual place is environment variables, which are always text.

A Pydantic model turns that text into typed values and refuses a bad configuration. `lru_cache` reads the environment only once, and `Depends(get_settings)` lets tests use other values.

`SecretStr` hides the value when it is printed. There is also the pydantic-settings package, which does this reading for you; this guide uses only the installed packages, so that the mechanism is visible.

## Examples

The settings have defaults, a limit and a key that never appears:

The example is the file `inventory-service/steps/m03/examples/settings.py`:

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

Run the example in one terminal:

```bash
python -m uvicorn settings:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/settings
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"serviceName":"Inventory Service","pageSize":10,"supplierKey":"**********"}
```

Without any variable, the defaults are used. Stop the server, set a variable and start it again in the same terminal; `pageSize` becomes 25. On macOS or Linux:

```bash
export INVENTORY_PAGE_SIZE=25
```

In Windows PowerShell:

```powershell
$env:INVENTORY_PAGE_SIZE = "25"
```

With 500, the settings are refused, because the limit is 50.

## Common errors

Changing the variable with the server running: the value was already read, so restart. Setting it in one terminal and running in another: each terminal has its own environment. Reading `os.environ` in many files: nobody knows any more which settings exist.

## Safety

Never commit a real key, not even in an example or in a default. A `.env` file with real values belongs in `.gitignore`. If a key has been published, deleting the line is not enough: replace the key.

## Guided activity

Work in the folder `inventory-service/steps/m03/start/inventory`, which you created in the activity of the routers lesson. Run the application with this command, and restart it after each change:

```bash
python -m uvicorn inventory.main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Create `settings.py` with `service_name` and `page_size`, use the name in the title of the application and `page_size` as the default of `limit`. In this example, a bad value appears only on the first request; by calling `get_settings()` in `main.py`, it prevents the service from starting, which is better.

## Summary

Read the environment in one place, validate with a model and keep secrets out of the repository.

## Navigation

[Guide](../../../README.md) · [Previous: Organizing with APIRouter](../routers/README.md) · [Next: Lifespan: Startup and Shutdown](../lifespan/README.md)
