import hashlib
import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.security import APIKeyHeader

app = FastAPI(title="API keys and security headers")
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)
# Only the hash of each key is stored. The fictional key itself is in the requests folder.
KEY_HASHES = {"label-printer": "0487a1aebeb3cbf2b172da68e7af134d131f98cabafca2ec3d820cd246970a67"}


@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Cache-Control"] = "no-store"
    return response


def get_client(key: Annotated[str | None, Depends(api_key_header)]) -> str:
    received = hashlib.sha256((key or "").encode()).hexdigest()
    for name, stored in KEY_HASHES.items():
        if secrets.compare_digest(received, stored):
            return name
    raise HTTPException(401, "Missing or invalid API key.", headers={"WWW-Authenticate": "APIKey"})


@app.get("/labels/{sku}")
def read_label(sku: str, client: Annotated[str, Depends(get_client)]):
    return {"sku": sku, "client": client}


@app.get("/health")
def health():
    return {"status": "ok"}
