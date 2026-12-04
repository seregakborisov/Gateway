from typing import Annotated

from fastapi import APIRouter, Depends, Request

from config import LESSONS_URL
from dependencies.verified import get_verified_user
from dependencies.teacher_or_admin import teacher_or_admin
from models.models import LessonCreate
from utils.forward_request import forward_request, get_token


router = APIRouter()


@router.post("/lessons/create_lesson")
async def create_lesson(
    request: Request,
    lesson_data: LessonCreate,
    current_user: Annotated[dict, Depends(get_verified_user)],
):
    await teacher_or_admin(current_user)

    token = get_token(request)

    return await forward_request(
        LESSONS_URL + "/create_lesson",
        request,
        token,
    )
