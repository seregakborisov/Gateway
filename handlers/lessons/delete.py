from typing import Annotated

from fastapi import APIRouter, Depends, Request

from config import LESSONS_URL
from dependencies.verified import get_verified_user
from dependencies.teacher_or_admin import teacher_or_admin
from utils.forward_request import forward_request, get_token


router = APIRouter()


@router.delete("/lessons/delete")
async def lesson_delete(
    current_user: Annotated[dict, Depends(get_verified_user)],
    request: Request,
    lesson_id: int,
):
    await teacher_or_admin(current_user)

    token = get_token(request)

    return await forward_request(
        LESSONS_URL + "/lesson_delete",
        request,
        token,
    )
