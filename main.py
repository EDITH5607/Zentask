from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="ZenTask API")

class Task(BaseModel):
      id:int
      title:str
      description:Optional[str] = None
      is_completed: bool = False

task_db = {}

@app.get('/health')
async def health_check():
      return {"status":"Healthy"}

@app.get('/tasks')
async def get_task()->dict:
      return task_db

@app.post('/tasks')
async def create_task(task:Task):
      task_db[task.id] = task
      return {"message":"Task Created successfully", "Task":task}

@app.delete('/tasks/{task_id}')
async def delete_task(task_id:int):
      if task_id not in task_db:
            raise HTTPException(status_code=404,detail="invalid Task!!")
      task_db.pop(task_id)
      return {"message":f"Task {task_id} is deleted"}






