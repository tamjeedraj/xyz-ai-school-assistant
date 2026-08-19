from backend.data.school_data import users, students


def get_user(user_id: str):
    return users.get(user_id)


def can_view_own_attendance(user_id: str) -> bool:
    user = get_user(user_id)

    if not user:
        return False

    return user["role"] == "student"


def can_view_child_attendance(user_id: str, student_id: str) -> bool:
    user = get_user(user_id)

    if not user:
        return False

    if user["role"] != "parent":
        return False

    return student_id in user.get("child_ids", [])


def can_mark_attendance(user_id: str) -> bool:
    user = get_user(user_id)

    if not user:
        return False

    return user["role"] == "teacher"


def can_view_school_analytics(user_id: str) -> bool:
    user = get_user(user_id)

    if not user:
        return False

    return user["role"] == "principal"