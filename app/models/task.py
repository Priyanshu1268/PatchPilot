from pydantic import BaseModel, Field

class TaskRequest(BaseModel):
    description: str = Field(min_length=5, max_length=2000)

class TaskResponse(BaseModel):
    task: str
    status: str
    result: dict
