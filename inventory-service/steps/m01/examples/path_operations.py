from fastapi import FastAPI

app = FastAPI(title="Stock counter")
counter = {"value": 0, "reviewed": False}


@app.get("/counter")
def read_counter():
    return counter


@app.post("/counter/entries")
def add_entry():
    counter["value"] += 1
    return counter


@app.put("/counter")
def replace_counter():
    counter.update({"value": 100, "reviewed": False})
    return counter


@app.patch("/counter")
def mark_reviewed():
    counter["reviewed"] = True
    return counter


@app.delete("/counter")
def reset_counter():
    counter.update({"value": 0, "reviewed": False})
    return counter
