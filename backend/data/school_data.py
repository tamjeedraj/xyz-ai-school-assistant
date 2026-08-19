# backend/data/school_data.py

# ============================================================
# STUDENTS
# ============================================================

students = {
    "student_001": {
        "id": "student_001",
        "name": "Rahul",
        "class_name": "10-A",
        "attendance": 91.2,
        "parent_id": "parent_001",
        "active": True,
    },

    "student_002": {
        "id": "student_002",
        "name": "Aman",
        "class_name": "10-A",
        "attendance": 87.5,
        "parent_id": "parent_002",
        "active": True,
    },

    "student_003": {
        "id": "student_003",
        "name": "Priya",
        "class_name": "9-B",
        "attendance": 94.0,
        "parent_id": "parent_003",
        "active": True,
    },

    "student_004": {
        "id": "student_004",
        "name": "Arjun",
        "class_name": "9-B",
        "attendance": 82.4,
        "parent_id": "parent_004",
        "active": True,
    },
}


# ============================================================
# USERS
# ============================================================

users = {
    # --------------------------------------------------------
    # STUDENTS
    # --------------------------------------------------------

    "student_001": {
        "id": "student_001",
        "name": "Rahul",
        "role": "student",
        "student_id": "student_001",
        "active": True,
    },

    "student_002": {
        "id": "student_002",
        "name": "Aman",
        "role": "student",
        "student_id": "student_002",
        "active": True,
    },

    "student_003": {
        "id": "student_003",
        "name": "Priya",
        "role": "student",
        "student_id": "student_003",
        "active": True,
    },

    "student_004": {
        "id": "student_004",
        "name": "Arjun",
        "role": "student",
        "student_id": "student_004",
        "active": True,
    },

    # --------------------------------------------------------
    # PARENTS
    # --------------------------------------------------------

    "parent_001": {
        "id": "parent_001",
        "name": "Mr. Sharma",
        "role": "parent",
        "child_ids": [
            "student_001",
        ],
        "active": True,
    },

    "parent_002": {
        "id": "parent_002",
        "name": "Mr. Verma",
        "role": "parent",
        "child_ids": [
            "student_002",
        ],
        "active": True,
    },

    "parent_003": {
        "id": "parent_003",
        "name": "Mrs. Priya",
        "role": "parent",
        "child_ids": [
            "student_003",
        ],
        "active": True,
    },

    "parent_004": {
        "id": "parent_004",
        "name": "Mr. Singh",
        "role": "parent",
        "child_ids": [
            "student_004",
        ],
        "active": True,
    },

    # --------------------------------------------------------
    # TEACHER
    # --------------------------------------------------------

    "teacher_001": {
        "id": "teacher_001",
        "name": "Mrs. Priya",
        "role": "teacher",
        "classes": [
            "10-A",
            "9-B",
        ],
        "active": True,
    },

    # --------------------------------------------------------
    # PRINCIPAL
    # --------------------------------------------------------

    "principal_001": {
        "id": "principal_001",
        "name": "Dr. Mehta",
        "role": "principal",
        "active": True,
    },
}


# ============================================================
# SCHOOL STATISTICS
# ============================================================

school_stats = {
    "overall_attendance": 87.6,
    "total_students": len(students),
    "total_classes": 2,
    "classes": {
        "10-A": {
            "total_students": 2,
            "attendance": 89.35,
        },
        "9-B": {
            "total_students": 2,
            "attendance": 88.2,
        },
    },
}


# ============================================================
# LANGUAGE SUPPORT
# ============================================================

SUPPORTED_LANGUAGES = {
    "en": "English",
    "hi": "Hindi",
    "bn": "Bengali",
    "mr": "Marathi",
    "te": "Telugu",
    "ta": "Tamil",
    "gu": "Gujarati",
    "kn": "Kannada",
    "ml": "Malayalam",
    "pa": "Punjabi",
    "ur": "Urdu",
}


# ============================================================
# ROLE PERMISSIONS
# ============================================================

ROLE_PERMISSIONS = {
    "student": [
        "view_own_attendance",
        "request_teacher_support",
        "request_management_support",
    ],

    "parent": [
        "view_child_attendance",
        "request_teacher_support",
        "request_management_support",
    ],

    "teacher": [
        "mark_attendance",
        "view_student_attendance_history",
    ],

    "principal": [
        "mark_attendance",
        "view_student_attendance_history",
        "view_school_analytics",
    ],
}


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def get_user(user_id: str):
    """Return a user by authenticated user ID."""
    return users.get(user_id)


def get_student(student_id: str):
    """Return a student by student ID."""
    return students.get(student_id)


def get_user_role(user_id: str):
    """Return the authenticated user's role."""
    user = get_user(user_id)

    if not user:
        return None

    return user.get("role")


def get_authorized_children(user_id: str):
    """Return only children linked to the authenticated parent."""

    user = get_user(user_id)

    if not user or user.get("role") != "parent":
        return []

    child_ids = user.get("child_ids", [])

    return [
        students[student_id]
        for student_id in child_ids
        if student_id in students
    ]


def has_permission(
    user_id: str,
    permission: str,
):
    """Check role-based permission."""

    role = get_user_role(user_id)

    if not role:
        return False

    return permission in ROLE_PERMISSIONS.get(
        role,
        [],
    )