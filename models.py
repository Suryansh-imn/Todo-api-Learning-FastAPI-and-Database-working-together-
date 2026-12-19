from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime
from sqlalchemy.sql import func

from database import Base

class Task(Base):
    __tablename__="tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    is_completed=Column(Boolean,default=False)
    priority= Column(String, default="Medium")
    category=Column(String, default="none")
    created_at=Column(DateTime(timezone=True), server_default=func.now())

    
