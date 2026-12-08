
from fastapi import FastAPI, HTTPException, Body, Response
app = FastAPI()

tasks = [
    {"id": 1, "title": "Study Python", "done": False},
    {"id": 2, "title": "Complete assignment", "done": False},
    {"id": 3, "title": "Practice coding", "done": True}
]

@app.get("/")
def home():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/tasks")
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

@app.post("/tasks", status_code=201)
def create_task(payload: dict = Body(default=None)):
    if not isinstance(payload, dict):
        raise HTTPException(status_code=400, detail="Invalid input")

    title = payload.get("title")

    if not isinstance(title, str) or not title.strip():
        raise HTTPException(status_code=400, detail="Title is required")

    new_id = max(task["id"] for task in tasks) + 1

    new_task = {
        "id": new_id,
        "title": title.strip(),
        "done": False
    }

    tasks.append(new_task)

    return new_task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, payload: dict = Body(default=None)):
    if not isinstance(payload, dict):
        raise HTTPException(status_code=400, detail="Invalid input")

    for task in tasks:
        if task["id"] == task_id:

            if "title" in payload:
                if not isinstance(payload["title"], str) or not payload["title"].strip():
                    raise HTTPException(status_code=400, detail="Invalid title")
                task["title"] = payload["title"].strip()

            if "done" in payload:
                if not isinstance(payload["done"], bool):
                    raise HTTPException(status_code=400, detail="Invalid done value")
                task["done"] = payload["done"]

            if not payload or not set(payload).issubset({"title", "done"}):
                raise HTTPException(status_code=400, detail="Invalid fields")

            return task

    raise HTTPException(status_code=404, detail="Task not found")

from fastapi import Response

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return Response(status_code=204)

    raise HTTPException(status_code=404, detail="Task not found")


    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )
