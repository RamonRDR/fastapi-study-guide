# Hash de contraseñas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Guardar contraseñas solo como hashes con salt y verificarlas en tiempo constante

## Prerrequisitos

[Fundamentos de seguridad para APIs](../security-fundamentals/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una contraseña nunca debe guardarse. Guarda su hash: un valor calculado a partir de la contraseña que no permite el camino de vuelta. Al iniciar sesión, la biblioteca calcula de nuevo y compara.

Los hashes rápidos, como SHA-256, son malos para contraseñas, porque un atacante con la tabla prueba miles de millones de intentos. Argon2 es lento y usa memoria a propósito. También pone un salt, un valor aleatorio, en cada hash, así que contraseñas iguales tienen hashes distintos.

`PasswordHash.recommended()`, de pwdlib, usa Argon2id. `hash` crea el texto que se guarda, que ya incluye los parámetros y el salt, y `verify` compara en tiempo constante.

## Ejemplos

El ejemplo registra un usuario en memoria y comprueba contraseñas:

El ejemplo es el archivo `inventory-service/steps/m06/examples/password_hashing.py`:

```python
from fastapi import FastAPI, HTTPException
from pwdlib import PasswordHash
from pydantic import BaseModel, Field, SecretStr

app = FastAPI(title="Password hashing")
password_hash = PasswordHash.recommended()
DUMMY_HASH = password_hash.hash("nobody has this password")
hashes: dict[str, str] = {}


class Credentials(BaseModel):
    username: str = Field(pattern=r"^[a-z]{3,20}$")
    password: SecretStr = Field(min_length=12, max_length=128)


@app.post("/users", status_code=201)
def register(data: Credentials):
    if data.username in hashes:
        raise HTTPException(409, "This name is taken.")
    hashes[data.username] = password_hash.hash(data.password.get_secret_value())
    return {"username": data.username}


@app.post("/password-checks")
def check(data: Credentials):
    stored = hashes.get(data.username, DUMMY_HASH)
    valid = password_hash.verify(data.password.get_secret_value(), stored)
    return {"valid": valid and data.username in hashes}


@app.get("/hash-facts")
def hash_facts():
    first, second = password_hash.hash("same password"), password_hash.hash("same password")
    return {
        "algorithm": first.split("$")[1],
        "parameters": first.split("$")[3],
        "equalHashes": first == second,
        "bothVerify": password_hash.verify("same password", first) and password_hash.verify("same password", second),
    }
```

El archivo de la solicitud es `inventory-service/steps/m06/requests/register.json`:

```json
{
  "username": "carla",
  "password": "practice-password-carla"
}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn password_hashing:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/register.json"
curl -X POST http://127.0.0.1:8000/password-checks -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/register.json"
curl -X POST http://127.0.0.1:8000/password-checks -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/wrong-password.json"
curl -i -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/short-password.json"
curl http://127.0.0.1:8000/hash-facts
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
201 application/json
{"username":"carla"}

200 application/json
{"valid":true}

200 application/json
{"valid":false}

422 application/json
{"detail":[{"type":"too_short","loc":["body","password"],"msg":"Value should have at least 12 items after validation, not 5","input":"short","ctx":{"field_type":"Value","min_length":12,"actual_length":5}}]}

200 application/json
{"algorithm":"argon2id","parameters":"m=65536,t=3,p=4","equalHashes":false,"bothVerify":true}
```

La contraseña correcta se aceptó y la incorrecta no. La última respuesta muestra los parámetros dentro del hash y el efecto del salt: dos hashes de la misma contraseña son distintos, y ambos se verifican.

## Errores comunes

Comparar hashes con `==` después de calcular de nuevo: el salt cambia, así que nunca coinciden; usa `verify`. Cortar la contraseña o rechazar símbolos: acepta contraseñas largas, con un límite alto solo para evitar abusos. Responder más rápido cuando el usuario no existe: el ejemplo verifica un hash ficticio para gastar el mismo tiempo.

## Seguridad

Observa la respuesta 422: la validación devolvió la contraseña rechazada en `input`. Vuelve solo a quien la envió, pero no debe llegar a tus logs, así que no registres cuerpos de solicitud ni errores de validación de estas rutas. Usa contraseñas inventadas en esta práctica, nunca una de las tuyas.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m06/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Crea `users.py` en la carpeta start con una clase `User` (`username`, `role`, `hashed_password`, `disabled`) y dos usuarios ficticios. Crea sus hashes una vez con `PasswordHash.recommended().hash` en la consola de Python y pega solo los hashes en el archivo. Escribe `authenticate(username, password)`, que devuelve el usuario o `None`.

## Resumen

Guarda solo hashes lentos y con salt, y deja que la biblioteca los verifique.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Fundamentos de seguridad para APIs](../security-fundamentals/README.es.md) · [Siguiente: El flujo OAuth2 password](../oauth2-password-flow/README.es.md)
