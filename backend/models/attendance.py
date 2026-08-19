from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from backend.database import Base


class StudentAttendance(Base):
    __tablename__ = "student_attendance"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    student_id = Column(
        String,
        index=True,
        nullable=False
    )

    student_name = Column(
        String,
        nullable=False
    )

    class_name = Column(
        String,
        nullable=False
    )

    status = Column(
        String,
        nullable=False
    )

    date = Column(
        String,
        nullable=False
    )

    marked_by = Column(
        String,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )