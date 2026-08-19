from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.data.school_data import users
from backend.services.escalation import (
    create_teacher_request,
    create_management_request,
    get_teacher_request,
    get_management_request,
    get_my_teacher_requests,
    get_my_management_requests,
    get_all_escalation_requests,
)


router = APIRouter(
    prefix="/escalation",
    tags=["Escalation"],
)


# ============================================================
# REQUEST MODELS
# ============================================================

class EscalationRequest(BaseModel):
    user_id: str = Field(min_length=1)
    reason: str = Field(min_length=3, max_length=1000)


class RequestLookup(BaseModel):
    user_id: str = Field(min_length=1)
    request_id: str = Field(min_length=1)


# ============================================================
# VALIDATE USER
# ============================================================

def validate_user(user_id: str):
    user = users.get(user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found.",
        )

    return user


# ============================================================
# CONTACT TEACHER
# ============================================================

@router.post("/teacher")
def contact_teacher(request: EscalationRequest):

    user = validate_user(request.user_id)

    if user.get("role") not in ["student", "parent"]:
        raise HTTPException(
            status_code=403,
            detail=(
                "Only students and parents can "
                "contact a teacher."
            ),
        )

    result = create_teacher_request(
        user_id=request.user_id,
        reason=request.reason,
    )

    if not result.get("success"):
        raise HTTPException(
            status_code=400,
            detail=result.get(
                "error",
                "Unable to submit teacher request.",
            ),
        )

    return result


# ============================================================
# CONTACT MANAGEMENT
# ============================================================

@router.post("/management")
def contact_management(request: EscalationRequest):

    user = validate_user(request.user_id)

    if user.get("role") not in ["student", "parent"]:
        raise HTTPException(
            status_code=403,
            detail=(
                "Only students and parents can "
                "contact school management."
            ),
        )

    result = create_management_request(
        user_id=request.user_id,
        reason=request.reason,
    )

    if not result.get("success"):
        raise HTTPException(
            status_code=400,
            detail=result.get(
                "error",
                "Unable to submit management request.",
            ),
        )

    return result


# ============================================================
# GET MY TEACHER REQUESTS
# ============================================================

@router.get("/teacher/my/{user_id}")
def my_teacher_requests(user_id: str):

    validate_user(user_id)

    result = get_my_teacher_requests(
        user_id=user_id,
    )

    if not result.get("success"):
        raise HTTPException(
            status_code=400,
            detail=result.get(
                "error",
                "Unable to retrieve requests.",
            ),
        )

    return result


# ============================================================
# GET MY MANAGEMENT REQUESTS
# ============================================================

@router.get("/management/my/{user_id}")
def my_management_requests(user_id: str):

    validate_user(user_id)

    result = get_my_management_requests(
        user_id=user_id,
    )

    if not result.get("success"):
        raise HTTPException(
            status_code=400,
            detail=result.get(
                "error",
                "Unable to retrieve requests.",
            ),
        )

    return result


# ============================================================
# GET TEACHER REQUEST
# ============================================================

@router.post("/teacher/get")
def teacher_request_details(
    request: RequestLookup,
):

    validate_user(request.user_id)

    result = get_teacher_request(
        user_id=request.user_id,
        request_id=request.request_id,
    )

    if not result.get("success"):
        raise HTTPException(
            status_code=403,
            detail=result.get(
                "error",
                "Unable to retrieve request.",
            ),
        )

    return result


# ============================================================
# GET MANAGEMENT REQUEST
# ============================================================

@router.post("/management/get")
def management_request_details(
    request: RequestLookup,
):

    validate_user(request.user_id)

    result = get_management_request(
        user_id=request.user_id,
        request_id=request.request_id,
    )

    if not result.get("success"):
        raise HTTPException(
            status_code=403,
            detail=result.get(
                "error",
                "Unable to retrieve request.",
            ),
        )

    return result


# ============================================================
# PRINCIPAL - ALL ESCALATIONS
# ============================================================

@router.get("/all/{user_id}")
def all_escalation_requests(user_id: str):

    user = validate_user(user_id)

    if user.get("role") != "principal":
        raise HTTPException(
            status_code=403,
            detail=(
                "Only the principal can view "
                "all escalation requests."
            ),
        )

    result = get_all_escalation_requests(
        user_id=user_id,
    )

    if not result.get("success"):
        raise HTTPException(
            status_code=403,
            detail=result.get(
                "error",
                "Unable to retrieve escalation requests.",
            ),
        )

    return result