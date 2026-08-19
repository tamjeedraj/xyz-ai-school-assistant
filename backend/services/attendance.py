
from datetime import datetime

from sqlalchemy.orm import Session

from backend.models.attendance import StudentAttendance
from backend.data.school_data import students
from backend.services.permissions import can_mark_attendance


def mark_student_attendance(
    db: Session,
    user_id: str,
    student_name: str,
    status: str,
):
    # ---------------------------------------------------------
    # 1. Teacher permission check
    # ---------------------------------------------------------

    if not can_mark_attendance(user_id):
        return {
            "success": False,
            "error": "Only authorized teachers can mark attendance.",
        }

    # ---------------------------------------------------------
    # 2. Validate status
    # ---------------------------------------------------------

    status = status.strip().lower()

    if status not in ["present", "absent"]:
        return {
            "success": False,
            "error": "Invalid attendance status. Use present or absent.",
        }

    # ---------------------------------------------------------
    # 3. Validate student name
    # ---------------------------------------------------------

    if not student_name or not student_name.strip():
        return {
            "success": False,
            "error": "Student name is required.",
        }

    search_name = student_name.strip().lower()

    # ---------------------------------------------------------
    # 4. Find student
    # ---------------------------------------------------------

    matched_students = [
        student
        for student in students.values()
        if student.get("name", "").strip().lower() == search_name
    ]

    if not matched_students:
        return {
            "success": False,
            "error": f"Student '{student_name}' was not found.",
        }

    # ---------------------------------------------------------
    # 5. Prevent ambiguous names
    # ---------------------------------------------------------

    if len(matched_students) > 1:
        return {
            "success": False,
            "error": (
                f"Multiple students were found with the name "
                f"'{student_name}'. Please provide the class name "
                f"or Student ID."
            ),
        }

    student = matched_students[0]

    # ---------------------------------------------------------
    # 6. Prevent duplicate attendance for same student/date
    # ---------------------------------------------------------

    today = datetime.utcnow().date().isoformat()

    existing_record = (
        db.query(StudentAttendance)
        .filter(
            StudentAttendance.student_id == student["id"],
            StudentAttendance.date == today,
        )
        .first()
    )

    if existing_record:
        existing_record.status = status
        existing_record.marked_by = user_id
        existing_record.created_at = datetime.utcnow()

        db.commit()
        db.refresh(existing_record)

        return {
            "success": True,
            "updated": True,
            "student_id": student["id"],
            "student_name": student["name"],
            "class_name": student["class_name"],
            "status": status,
            "date": today,
            "message": (
                f"{student['name']} from class "
                f"{student['class_name']} attendance "
                f"has been updated to {status}."
            ),
        }

    # ---------------------------------------------------------
    # 7. Create database attendance record
    # ---------------------------------------------------------

    attendance = StudentAttendance(
        student_id=student["id"],
        student_name=student["name"],
        class_name=student["class_name"],
        status=status,
        date=today,
        marked_by=user_id,
    )

    db.add(attendance)
    db.commit()
    db.refresh(attendance)

    # ---------------------------------------------------------
    # 8. Return confirmed database result
    # ---------------------------------------------------------

    return {
        "success": True,
        "created": True,
        "attendance_id": attendance.id,
        "student_id": student["id"],
        "student_name": student["name"],
        "class_name": student["class_name"],
        "status": status,
        "date": today,
        "message": (
            f"{student['name']} from class "
            f"{student['class_name']} has been marked "
            f"{status} successfully."
        ),
    }