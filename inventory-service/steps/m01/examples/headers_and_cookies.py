from typing import Annotated

from fastapi import Cookie, FastAPI, Header

app = FastAPI(title="Headers and cookies")


@app.get("/context")
def read_context(
    x_request_id: Annotated[str | None, Header()] = None,
    accept_language: Annotated[str, Header()] = "en",
    theme: Annotated[str, Cookie()] = "light",
):
    return {"requestId": x_request_id, "language": accept_language, "theme": theme}
