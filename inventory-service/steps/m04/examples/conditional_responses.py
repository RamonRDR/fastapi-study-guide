from typing import Annotated

from fastapi import FastAPI, Header, HTTPException, Response, status

app = FastAPI(title="Conditional responses")
product = {"name": "USB-C cable 1 m", "version": 1}


def current_etag() -> str:
    return f'"v{product["version"]}"'


@app.get("/product")
def read_product(response: Response, if_none_match: Annotated[str | None, Header()] = None):
    if if_none_match == current_etag():
        return Response(status_code=status.HTTP_304_NOT_MODIFIED, headers={"ETag": current_etag()})
    response.headers["ETag"] = current_etag()
    return {"name": product["name"]}


@app.put("/product", status_code=status.HTTP_204_NO_CONTENT)
def rename_product(name: str, if_match: Annotated[str, Header()]):
    if if_match != current_etag():
        raise HTTPException(status.HTTP_412_PRECONDITION_FAILED, "The product changed. Read it again.")
    product.update(name=name, version=product["version"] + 1)
    return Response(status_code=status.HTTP_204_NO_CONTENT, headers={"ETag": current_etag()})
