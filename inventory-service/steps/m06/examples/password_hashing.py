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
