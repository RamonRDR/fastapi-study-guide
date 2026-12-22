# Subdependencias, caché y alias con Annotated

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encadenar subdependencias y reutilizarlas con alias de Annotated

## Prerrequisitos

[Dependencias de clase y dependencias con yield](../class-and-yield-dependencies/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una dependencia puede declarar sus propias dependencias. FastAPI arma la cadena y la resuelve de dentro hacia fuera.

En una solicitud, cada dependencia se ejecuta una sola vez, aunque varias otras la pidan; el resultado se reutiliza. En la siguiente solicitud se ejecuta de nuevo. Si necesitas una llamada nueva cada vez, existe `Depends(..., use_cache=False)`.

`Annotated` permite dar un nombre a la declaración completa, como `Language`. Las rutas quedan cortas, y un cambio en la dependencia ocurre en un solo lugar.

## Ejemplos

La ruta necesita el saludo y el idioma, y el saludo también necesita el idioma:

El ejemplo es el archivo `inventory-service/steps/m03/examples/sub_dependencies.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, Header

app = FastAPI(title="Sub-dependencies")
calls = {"language": 0}


def get_language(accept_language: Annotated[str, Header()] = "en") -> str:
    calls["language"] += 1
    return "pt" if accept_language.lower().startswith("pt") else "en"


Language = Annotated[str, Depends(get_language)]


def get_greeting(language: Language) -> str:
    return {"pt": "Olá", "en": "Hello"}[language]


Greeting = Annotated[str, Depends(get_greeting)]


@app.get("/welcome")
def welcome(greeting: Greeting, language: Language):
    return {"greeting": greeting, "language": language, "languageCalls": calls["language"]}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn sub_dependencies:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/welcome -H "Accept-Language: pt-BR"
curl http://127.0.0.1:8000/welcome
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"greeting":"Olá","language":"pt","languageCalls":1}

200 application/json
{"greeting":"Hello","language":"en","languageCalls":2}
```

El contador subió uno en cada solicitud, no dos, aunque dos lugares pidieron el idioma.

## Errores comunes

Creer que la caché dura entre solicitudes: vale solo para la actual; para guardar algo más tiempo, usa el lifespan, en este mismo módulo. Una cadena con muchos niveles: es difícil saber de dónde viene un valor. Dos dependencias que dependen una de la otra: el código ni siquiera carga.

## Seguridad

Ordena la cadena para que la comprobación vaya antes que el trabajo: una dependencia que lee datos privados debe depender de la que identifica al usuario.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m03/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Crea el alias `PageOptions = Annotated[Page, Depends()]` y úsalo en la ruta. Después crea una dependencia `get_product(sku: Sku)`, que encuentra el producto o responde 404, y úsala en GET /products/{sku}.

## Resumen

Las dependencias forman una cadena, cada una se ejecuta una vez por solicitud, y `Annotated` les da nombres cortos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Dependencias de clase y dependencias con yield](../class-and-yield-dependencies/README.es.md) · [Siguiente: Organizar con APIRouter](../routers/README.es.md)
