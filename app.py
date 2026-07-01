from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Task Manager API")

# Temporary storage for tasks
tasks = []

# Task model
class Task(BaseModel):
    title: str
    description: str
    completed: bool = False

# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Task Manager API"}

# Get all tasks
@app.get("/tasks")
def get_tasks():
    return tasks

# Add a new task
@app.post("/tasks")
def add_task(task: Task):
    task_data = task.model_dump()
    task_data["id"] = len(tasks) + 1
    tasks.append(task_data)
    return {
        "message": "Task added successfully",
        "task": task_data
    }

# Get a task by ID
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return {"message": "Task not found"}

# Update a task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = updated_task.title
            task["description"] = updated_task.description
            task["completed"] = updated_task.completed
            return {
                "message": "Task updated successfully",
                "task": task
            }
    return {"message": "Task not found"}

# Delete a task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return {"message": "Task deleted successfully"}
    return {"message": "Task not found"}