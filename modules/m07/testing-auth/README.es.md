# Probar autenticación y autorización

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Probar rutas protegidas para 401, 403 y acceso permitido

## Prerrequisitos

[Probar con una base de datos aislada](../database-tests/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Las pruebas de acceso deben demostrar los rechazos. Para cada ruta protegida, comprueba tres resultados: 401 sin una identidad válida, 403 con una identidad sin permiso, y éxito con la correcta.

La identidad falla de varios modos: ningún token, un texto inventado, un token expirado, un token firmado con otra clave, un usuario que ya no existe. `parametrize` los pone todos en una tabla.

Crea tokens en las pruebas con una función pequeña, usando la clave del proceso de prueba. En estas pruebas, no sustituyas la autenticación: es exactamente lo que estás comprobando. Sustitúyela solo en pruebas sobre otro tema.

## Ejemplos

Las cinco formas de identidad inválida, una tabla de permisos y una prueba que mira todas las rutas:

El ejemplo es el archivo `inventory-service/steps/m07/examples/test_protected.py`:

```python
import secrets
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from fastapi.testclient import TestClient
from protected_app import SECRET_KEY, app

client = TestClient(app)


def bearer(username, minutes=5, key=SECRET_KEY):
    claims = {"sub": username, "exp": datetime.now(timezone.utc) + timedelta(minutes=minutes)}
    return {"Authorization": "Bearer " + jwt.encode(claims, key, algorithm="HS256")}


@pytest.mark.parametrize("headers", [
    pytest.param({}, id="no token"),
    pytest.param({"Authorization": "Bearer not-a-token"}, id="invented token"),
    pytest.param(bearer("ana", minutes=-1), id="expired token"),
    pytest.param(bearer("ana", key=secrets.token_urlsafe(32)), id="signed with another key"),
    pytest.param(bearer("carla"), id="unknown user"),
])
def test_without_a_valid_identity(headers):
    response = client.get("/stock", headers=headers)
    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Bearer"


@pytest.mark.parametrize(("username", "method", "path", "expected"), [
    ("bruno", "GET", "/stock", 200),
    ("bruno", "DELETE", "/stock/CBL-001", 403),
    ("ana", "GET", "/stock", 200),
    ("ana", "DELETE", "/stock/CBL-001", 204),
])
def test_permissions(username, method, path, expected):
    assert client.request(method, path, headers=bearer(username)).status_code == expected


def test_every_route_requires_a_token():
    public = [path for path, operations in app.openapi()["paths"].items()
              for operation in operations.values() if not operation.get("security")]
    assert public == []
```

`inventory-service/steps/m07/examples/protected_app.py`:

```python
import os
import secrets
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer

app = FastAPI(title="Protected stock")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
roles = {"ana": "manager", "bruno": "viewer"}


def get_role(token: Annotated[str, Depends(oauth2_scheme)]) -> str:
    try:
        claims = jwt.decode(token, SECRET_KEY, algorithms=["HS256"], options={"require": ["sub", "exp"]})
        return roles[claims["sub"]]
    except (jwt.InvalidTokenError, KeyError):
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": "Bearer"}) from None


@app.get("/stock")
def read_stock(role: Annotated[str, Depends(get_role)]):
    return {"CBL-001": 120}


@app.delete("/stock/{sku}", status_code=204)
def delete_stock(sku: str, role: Annotated[str, Depends(get_role)]):
    if role != "manager":
        raise HTTPException(403, "Not enough permissions.")
```

Ejecuta las pruebas. No hace falta ningún servidor. La salida está debajo del comando; pytest también muestra el tiempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_protected.py
```

```text
.......... [100%]
10 passed
```

## Resultados esperados

Diez pruebas pasaron. La última lee el documento OpenAPI y falla cuando alguien añade una ruta sin protección, incluso antes de que alguien escriba una prueba para ella.

## Errores comunes

Probar solo con el administrador: todo rechazo pasa sin probarse. Esperar 403 sin token: aquí es 401. Una lista de rutas públicas que crece sin revisión: escribe las excepciones en la prueba, una a una.

## Seguridad

La prueba de todas las rutas ve solo las dependencias de seguridad que aparecen en OpenAPI. Confirma que la ruta pide un token, no que la regla sea correcta; la tabla de permisos hace eso. Nunca uses una clave de producción ni un token real en las pruebas.

## Actividad guiada

Trabaja en la carpeta `inventory-service/steps/m07/start`. La aplicación está en `main.py` y tiene un error plantado; no lo corrijas antes de que una prueba lo encuentre. Escribe tus pruebas en `test_inventory.py`, que ya tiene la primera, y ejecútalas con este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Escribe una función `bearer(username, minutes)` y prueba POST /products/CBL-001/exits: sin token, con uno expirado, con Bruno y con Ana. Después escribe la prueba de todas las rutas, con `/health` como la única pública.

## Resumen

Demuestra el 401, el 403 y el éxito, y protege las rutas que aún no existen.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Probar con una base de datos aislada](../database-tests/README.es.md) · [Siguiente: Fixtures, factories y datos ficticios](../fixtures-and-factories/README.es.md)
