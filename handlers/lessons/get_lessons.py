from typing import Annotated

from fastapi import APIRouter, Depends, Request

from config import LESSONS_URL
from dependencies.verified import get_verified_user
from utils.forward_request import forward_request, get_token


router = APIRouter()


@router.get("/lessons/get_lessons")
async def lessons_get(
    request: Request,
    current_user: Annotated[dict, Depends(get_verified_user)],
):
    token = get_token(request)

    return await forward_request(
        LESSONS_URL + "/all_lessons",
        request,
        token,
    )
