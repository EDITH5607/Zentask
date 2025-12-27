from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException
from src.schemas import Task
from typing import AsyncContextManager
from src.database import get_session,engine
from src.models import Base, TaskModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select


@asynccontextmanager
async def create_db(app:FastAPI):
      print("Database tables created. App is starting up...")      
      async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
      yield 
      await engine.dispose()
      print("Database connection closed. App is shutting down...")

app = FastAPI(title="ZenTask API",lifespan=create_db)




@app.get('/health')
async def health_check():
      return {"status":"Healthy"}



@app.get('/tasks')
async def get_task(db:AsyncSession=Depends(get_session)):
      result = await db.execute(select(TaskModel))
      tasks = result.scalars().all()
      return tasks




@app.post('/tasks')
async def create_task(task:Task,db:AsyncSession = Depends(get_session)):
      new_task = TaskModel(
            title = task.title,
            description = task.description,
            is_completed = task.is_completed
      )
      db.add(new_task)
      await db.commit()
      await db.refresh(new_task)
      return {"message":"Task Created successfully", "Task":new_task}



@app.delete('/tasks/{task_id}')
async def delete_task(task_id:int,db:AsyncSession = Depends(get_session)):
      result =await db.execute(select(TaskModel).where(TaskModel.id==task_id))
      task = result.scalar_one_or_none() 
      if not task:
            raise HTTPException(status_code=404,detail="Task Not Found!!!!")
      await db.delete(task)
      await db.commit()
      return {"message": f"Task {task_id} is deleted"}



