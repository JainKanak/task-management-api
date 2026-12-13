from sqlalchemy import Column, Integer, String, Text, Date
from app.database import Base

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(100), nullable=False)

    description = Column(Text, nullable=True)

    priority = Column(String(20), default="Medium")

    status = Column(String(20), default="Pending")

    due_date = Column(Date, nullable=True)
