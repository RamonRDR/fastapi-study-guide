from auth import CurrentUser, get_current_user, router
from fastapi import APIRouter, Depends, FastAPI

app = FastAPI(title="Current user")
app.include_router(router)
reports = APIRouter(prefix="/reports", dependencies=[Depends(get_current_user)])


@app.get("/me")
def read_me(user: CurrentUser):
    return {"username": user.username, "role": user.role}


@app.delete("/me", status_code=204)
def disable_me(user: CurrentUser):
    user.disabled = True


@reports.get("/stock")
def stock_report():
    return {"items": 145}


app.include_router(reports)
