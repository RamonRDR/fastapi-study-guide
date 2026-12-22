# Emitir y validar tokens

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Emitir tokens firmados y con expiración y rechazar tokens inválidos o expirados con 401

## Prerrequisitos

[El flujo OAuth2 password](../oauth2-password-flow/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Un JWT lleva sus propios datos. Tiene tres partes separadas por puntos: header, claims y firma. El servidor firma con una clave secreta y después solo comprueba la firma, sin buscar el token en una tabla.

Los claims usados aquí tienen nombres registrados: `sub` es el usuario, `iat` el momento de creación y `exp` el momento en que expira. PyJWT rechaza por sí solo un token expirado.

Al leer, indica qué algoritmos se aceptan y qué claims son obligatorios. Todo fallo se convierte en el mismo 401. Usa duraciones cortas, como 15 minutos, porque un token firmado sigue siendo válido hasta que expira.

## Ejemplos

El ejemplo emite un token válido y uno que ya expiró:

En los comandos, cambia la palabra TOKEN por el valor de `access_token` del último inicio de sesión.

El ejemplo es el archivo `inventory-service/steps/m06/examples/tokens.py`:

```python
import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.security import OAuth2PasswordBearer

app = FastAPI(title="Tokens")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="demo-tokens")
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
ALGORITHM = "HS256"


def create_token(username: str, lifetime: timedelta) -> str:
    now = datetime.now(timezone.utc)
    return jwt.encode({"sub": username, "iat": now, "exp": now + lifetime}, SECRET_KEY, algorithm=ALGORITHM)


def read_token(token: Annotated[str, Depends(oauth2_scheme)]) -> dict:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM], options={"require": ["sub", "exp"]})
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": "Bearer"}) from None


# Only for this example: it gives a token to anybody, even one that has already expired.
@app.post("/demo-tokens")
def issue_demo_token(seconds: Annotated[int, Query(ge=-60, le=900)] = 900):
    return {"access_token": create_token("ana", timedelta(seconds=seconds)), "token_type": "bearer"}


@app.get("/claims")
def read_claims(claims: Annotated[dict, Depends(read_token)]):
    return {"sub": claims["sub"], "lifetimeSeconds": claims["exp"] - claims["iat"]}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn tokens:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -X POST http://127.0.0.1:8000/demo-tokens
curl http://127.0.0.1:8000/claims -H "Authorization: Bearer TOKEN"
curl -i http://127.0.0.1:8000/claims -H "Authorization: Bearer not-a-token"
curl -X POST "http://127.0.0.1:8000/demo-tokens?seconds=-60"
curl -i http://127.0.0.1:8000/claims -H "Authorization: Bearer TOKEN"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"access_token":"TOKEN","token_type":"bearer"}

200 application/json
{"sub":"ana","lifetimeSeconds":900}

401 application/json
www-authenticate: Bearer
{"detail":"Invalid or expired token."}

200 application/json
{"access_token":"TOKEN","token_type":"bearer"}

401 application/json
www-authenticate: Bearer
{"detail":"Invalid or expired token."}
```

El primer token se aceptó y dura 900 segundos. El texto inventado y el token expirado recibieron el mismo 401, sin detalles sobre el motivo.

Tu token es un texto largo, distinto en cada inicio de sesión; aquí la palabra TOKEN está en su lugar.

## Errores comunes

Poner una contraseña o datos personales en los claims: el token está firmado, no cifrado, y cualquiera lo lee. Leer con `verify_signature` desactivado: cualquier token pasa. No fijar `algorithms`: el token elegiría cómo se verifica. Todos los tokens fallan después de reiniciar: sin la variable, la clave es nueva cada vez.

## Seguridad

La clave nunca va en el código. El ejemplo lee `PRACTICE_SECRET_KEY` y, sin ella, crea una clave aleatoria que dura mientras el servidor funciona. Este comando crea una; HS256 necesita al menos 32 bytes:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m06/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Cambia el diccionario de tokens por JWT: crea `security.py` con una función que emite el token por 15 minutos y otra que lo lee. Toma la clave de `INVENTORY_SECRET_KEY` y niégate a iniciar con una clave corta. Cambia una letra en medio de tu token y confirma el 401.

## Resumen

Firma, define la expiración, fija el algoritmo y responde a todo fallo de la misma forma.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: El flujo OAuth2 password](../oauth2-password-flow/README.es.md) · [Siguiente: La dependencia del usuario actual](../current-user/README.es.md)
