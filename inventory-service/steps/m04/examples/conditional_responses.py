from threading import Lock
from typing import Annotated

from fastapi import FastAPI, Header, HTTPException, Response, status

app = FastAPI(title="Conditional responses")
product = {"name": "USB-C cable 1 m", "version": 1}
lock = Lock()


def current_etag() -> str:
    return f'"v{product["version"]}"'


@app.get("/product")
def read_product(response: Response, if_none_match: Annotated[str | None, Header()] = None):
    with lock:
        name, etag = product["name"], current_etag()
    if if_none_match == etag:
        return Response(status_code=status.HTTP_304_NOT_MODIFIED, headers={"ETag": etag})
    response.headers["ETag"] = etag
    return {"name": name}


@app.put("/product", status_code=status.HTTP_204_NO_CONTENT)
def rename_product(name: str, if_match: Annotated[str, Header()]):
    # Compare and change in one step: another request must not run between the two.
    with lock:
        if if_match != current_etag():
            raise HTTPException(status.HTTP_412_PRECONDITION_FAILED, "The product changed. Read it again.")
        product.update(name=name, version=product["version"] + 1)
        etag = current_etag()
    return Response(status_code=status.HTTP_204_NO_CONTENT, headers={"ETag": etag})
