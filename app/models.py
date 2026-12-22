
from sqlalchemy import Column, Integer, String, Date, DateTime
from sqlalchemy.sql import func

from app.database import Base


class Task(Base):
    __tablename__ = "tasks"

    # Unique task ID
    id = Column(Integer, primary_key=True, index=True)

    # Task information
    title = Column(String(150), nullable=False)
    description = Column(String, nullable=True)
    subject = Column(String(100), nullable=False)

    # Task classification
    priority = Column(String(20), default="Medium")
    status = Column(String(20), default="Pending")

    # Deadline
    due_date = Column(Date, nullable=False)

    # Creation timestamp
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
