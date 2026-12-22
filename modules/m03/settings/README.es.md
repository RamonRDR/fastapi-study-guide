# Configuración y variables de entorno

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Cargar configuración tipada desde variables de entorno sin versionar secretos

## Prerrequisitos

[Organizar con APIRouter](../routers/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Lo que cambia entre tu computadora y un servidor no debe estar en el código: nombres, límites, direcciones y claves. El lugar habitual son las variables de entorno, que siempre son texto.

Un modelo de Pydantic convierte ese texto en valores tipados y rechaza una mala configuración. `lru_cache` lee el entorno una sola vez, y `Depends(get_settings)` permite que las pruebas usen otros valores.

`SecretStr` oculta el valor cuando se imprime. También existe el paquete pydantic-settings, que hace esa lectura por ti; esta guía usa solo los paquetes instalados, para que el mecanismo sea visible.

## Ejemplos

La configuración tiene valores por defecto, un límite y una clave que nunca aparece:

El ejemplo es el archivo `inventory-service/steps/m03/examples/settings.py`:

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

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn settings:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/settings
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"serviceName":"Inventory Service","pageSize":10,"supplierKey":"**********"}
```

Sin ninguna variable, valen los valores por defecto. Detén el servidor, define una variable e inícialo de nuevo en la misma terminal; `pageSize` pasa a 25. En macOS o Linux:

```bash
export INVENTORY_PAGE_SIZE=25
```

En Windows PowerShell:

```powershell
$env:INVENTORY_PAGE_SIZE = "25"
```

Con 500, la configuración se rechaza, porque el límite es 50.

## Errores comunes

Cambiar la variable con el servidor en marcha: el valor ya se leyó, así que reinicia. Definirla en una terminal y ejecutar en otra: cada terminal tiene su propio entorno. Leer `os.environ` en muchos archivos: ya nadie sabe qué configuración existe.

## Seguridad

Nunca subas una clave real al repositorio, ni en un ejemplo ni en un valor por defecto. Un archivo `.env` con valores reales debe estar en `.gitignore`. Si una clave se publicó, borrar la línea no basta: cambia la clave.

## Actividad guiada

Trabaja en la carpeta `inventory-service/steps/m03/start/inventory`, que creaste en la actividad de la lección sobre routers. Ejecuta la aplicación con este comando y reiníciala después de cada cambio:

```bash
python -m uvicorn inventory.main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Crea `settings.py` con `service_name` y `page_size`, usa el nombre en el título de la aplicación y `page_size` como valor por defecto de `limit`. En este ejemplo, un valor malo aparece solo en la primera solicitud; al llamar a `get_settings()` en `main.py`, impide que el servicio inicie, y eso es mejor.

## Resumen

Lee el entorno en un solo lugar, valida con un modelo y mantén los secretos fuera del repositorio.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Organizar con APIRouter](../routers/README.es.md) · [Siguiente: Lifespan: arranque y cierre](../lifespan/README.es.md)
