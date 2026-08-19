# backend/services/escalation.py

from datetime import datetime, timezone
from uuid import uuid4

from backend.data.school_data import users


# ============================================================
# IN-MEMORY REQUEST STORAGE
# ============================================================

teacher_requests = {}
management_requests = {}


# ============================================================
# HELPERS
# ============================================================

def _utc_now():
    return datetime.now(timezone.utc).isoformat()


def _get_user(user_id: str):
    return users.get(user_id)


def _validate_reason(reason: str):
    if not isinstance(reason, str):
        return False, "Reason must be text."

    reason = reason.strip()

    if not reason:
        return False, "Reason is required."

    if len(reason) < 3:
        return False, "Reason is too short."

    if len(reason) > 1000:
        return False, "Reason must be 1000 characters or fewer."

    return True, reason


def _create_request(
    storage: dict,
    user_id: str,
    reason: str,
    request_type: str,
):
    user = _get_user(user_id)

    if not user:
        return {
            "success": False,
            "error": "User not found.",
        }

    valid, validated_reason = _validate_reason(reason)

    if not valid:
        return {
            "success": False,
            "error": validated_reason,
        }

    request_id = f"{request_type}_{uuid4().hex[:12]}"

    request = {
        "request_id": request_id,
        "user_id": user_id,
        "user_name": user.get("name"),
        "user_role": user.get("role"),
        "reason": validated_reason,
        "status": "submitted",
        "created_at": _utc_now(),
    }

    storage[request_id] = request

    return {
        "success": True,
        "request_id": request_id,
        "request_type": request_type,
        "status": "submitted",
        "message": (
            "Your request has been submitted successfully."
        ),
    }


# ============================================================
# TEACHER REQUEST
# ============================================================

def create_teacher_request(
    user_id: str,
    reason: str,
):
    user = _get_user(user_id)

    if not user:
        return {
            "success": False,
            "error": "User not found.",
        }

    if user.get("role") not in ["student", "parent"]:
        return {
            "success": False,
            "error": (
                "Only students and parents can contact "
                "a teacher through this request."
            ),
        }

    return _create_request(
        storage=teacher_requests,
        user_id=user_id,
        reason=reason,
        request_type="teacher",
    )


# ============================================================
# MANAGEMENT REQUEST
# ============================================================

def create_management_request(
    user_id: str,
    reason: str,
):
    user = _get_user(user_id)

    if not user:
        return {
            "success": False,
            "error": "User not found.",
        }

    if user.get("role") not in ["student", "parent"]:
        return {
            "success": False,
            "error": (
                "Only students and parents can contact "
                "school management through this request."
            ),
        }

    return _create_request(
        storage=management_requests,
        user_id=user_id,
        reason=reason,
        request_type="management",
    )


# ============================================================
# GET TEACHER REQUEST
# ============================================================

def get_teacher_request(
    user_id: str,
    request_id: str,
):
    request = teacher_requests.get(request_id)

    if not request:
        return {
            "success": False,
            "error": "Teacher request not found.",
        }

    user = _get_user(user_id)

    if not user:
        return {
            "success": False,
            "error": "User not found.",
        }

    if (
        request["user_id"] != user_id
        and user.get("role") != "principal"
    ):
        return {
            "success": False,
            "error": "Unauthorized access.",
        }

    return {
        "success": True,
        "request": request,
    }


# ============================================================
# GET MANAGEMENT REQUEST
# ============================================================

def get_management_request(
    user_id: str,
    request_id: str,
):
    request = management_requests.get(request_id)

    if not request:
        return {
            "success": False,
            "error": "Management request not found.",
        }

    user = _get_user(user_id)

    if not user:
        return {
            "success": False,
            "error": "User not found.",
        }

    if (
        request["user_id"] != user_id
        and user.get("role") != "principal"
    ):
        return {
            "success": False,
            "error": "Unauthorized access.",
        }

    return {
        "success": True,
        "request": request,
    }


# ============================================================
# LIST USER TEACHER REQUESTS
# ============================================================

def get_my_teacher_requests(user_id: str):
    user = _get_user(user_id)

    if not user:
        return {
            "success": False,
            "error": "User not found.",
        }

    requests = [
        request
        for request in teacher_requests.values()
        if request["user_id"] == user_id
    ]

    return {
        "success": True,
        "total": len(requests),
        "requests": requests,
    }


# ============================================================
# LIST USER MANAGEMENT REQUESTS
# ============================================================

def get_my_management_requests(user_id: str):
    user = _get_user(user_id)

    if not user:
        return {
            "success": False,
            "error": "User not found.",
        }

    requests = [
        request
        for request in management_requests.values()
        if request["user_id"] == user_id
    ]

    return {
        "success": True,
        "total": len(requests),
        "requests": requests,
    }


# ============================================================
# PRINCIPAL - VIEW ALL ESCALATIONS
# ============================================================

def get_all_escalation_requests(user_id: str):
    user = _get_user(user_id)

    if not user:
        return {
            "success": False,
            "error": "User not found.",
        }

    if user.get("role") != "principal":
        return {
            "success": False,
            "error": "Only the principal can view all escalation requests.",
        }

    return {
        "success": True,
        "teacher_requests": list(
            teacher_requests.values()
        ),
        "management_requests": list(
            management_requests.values()
        ),
        "total_teacher_requests": len(
            teacher_requests
        ),
        "total_management_requests": len(
            management_requests
        ),
    }