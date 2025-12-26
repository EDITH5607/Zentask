from sqlalchemy import Column,Integer,String,Boolean
from sqlalchemy.orm import DeclarativeBase



class Base(DeclarativeBase):
      pass

class TaskModel(Base):
      __tablename__ = "tasks"
      id = Column(Integer,primary_key=True,index=True)
      title  = Column(String,index=True)
      description =Column(String,nullable=True)
      is_completed = Column(Boolean,default=False)
