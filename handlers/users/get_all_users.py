from typing import Annotated

from fastapi import APIRouter, Depends, Request

from config import USERS_URL
from dependencies.verified import get_verified_user
from dependencies.teacher_or_admin import teacher_or_admin
from utils.forward_request import forward_request, get_token


router = APIRouter()


@router.get("/users/all_users")
async def users_get(
    request: Request,
    current_user: Annotated[dict, Depends(get_verified_user)],
):
    await teacher_or_admin(current_user)

    token = get_token(request)

    return await forward_request(
        USERS_URL + "/users",
        request,
        token,
    )
