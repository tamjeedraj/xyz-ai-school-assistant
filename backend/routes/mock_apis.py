from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.data.school_data import students, school_stats
from backend.services.permissions import (
    can_view_own_attendance,
    can_view_child_attendance,
    can_mark_attendance,
    can_view_school_analytics,
)

router = APIRouter(prefix="/api", tags=["Mock School APIs"])


class MarkAttendanceRequest(BaseModel):
    user_id: str
    student_id: str
    status: str


@router.get("/student/{student_id}/attendance")
def get_student_attendance(student_id: str, user_id: str):
    if not can_view_own_attendance(user_id):
        raise HTTPException(
            status_code=403,
            detail="You are not authorized to view this attendance."
        )

    if user_id != student_id:
        raise HTTPException(
            status_code=403,
            detail="You can only view your own attendance."
        )

    student = students.get(student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found."
        )

    return {
        "success": True,
        "student_name": student["name"],
        "attendance": student["attendance"]
    }


@router.get("/parent/child/{student_id}/attendance")
def get_child_attendance(student_id: str, user_id: str):
    if not can_view_child_attendance(user_id, student_id):
        raise HTTPException(
            status_code=403,
            detail="You are not authorized to view this child's attendance."
        )

    student = students.get(student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found."
        )

    return {
        "success": True,
        "student_name": student["name"],
        "attendance": student["attendance"]
    }


@router.post("/teacher/attendance")
def mark_attendance(request: MarkAttendanceRequest):
    if not can_mark_attendance(request.user_id):
        raise HTTPException(
            status_code=403,
            detail="Only teachers can mark attendance."
        )

    if request.status.lower() not in ["present", "absent"]:
        raise HTTPException(
            status_code=400,
            detail="Status must be present or absent."
        )

    student = students.get(request.student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found."
        )

    return {
        "success": True,
        "message": f"{student['name']} marked {request.status.lower()} successfully.",
        "student_id": request.student_id,
        "status": request.status.lower()
    }


@router.get("/principal/attendance")
def get_school_attendance(user_id: str):
    if not can_view_school_analytics(user_id):
        raise HTTPException(
            status_code=403,
            detail="Only the principal can view school-wide analytics."
        )

    return {
        "success": True,
        "overall_attendance": school_stats["overall_attendance"]
    }