from fastapi import FastAPI
from app.models.task import TaskRequest, TaskResponse
from app.agents.manager import ManagerAgent

app = FastAPI(title="PatchPilot", version="0.1.0")
manager = ManagerAgent()

@app.get("/health")
def health():
    return {"status": "ok", "project": "PatchPilot"}

@app.post("/tasks", response_model=TaskResponse)
def create_task(request: TaskRequest):
    result = manager.handle(request.description)
    return TaskResponse(task=request.description, status="analysed", result=result)
