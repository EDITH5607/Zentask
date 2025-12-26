from typing import Optional
from pydantic import BaseModel


class Task(BaseModel):
      id:int
      title:str
      description:Optional[str] = None
      is_completed: bool = False