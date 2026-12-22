from fastapi import FastAPI, status

app = FastAPI(title="Status codes")
tasks = {1: "Count the cables"}


@app.get("/tasks")
def list_tasks():
    return tasks


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task():
    task_id = max(tasks, default=0) + 1
    tasks[task_id] = "New task"
    return {"id": task_id, "title": tasks[task_id]}


@app.post("/reports", status_code=status.HTTP_202_ACCEPTED)
def request_report():
    return {"message": "The report was requested."}


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    tasks.pop(task_id, None)
