from typing import Annotated

from fastapi import APIRouter, Depends, Request

from config import USERS_URL
from dependencies.verified import get_verified_user
from models.models import UserSchema
from utils.forward_request import forward_request, get_token


router = APIRouter()


@router.put("/users/up_self")
async def users_up_self(
    user_data: UserSchema,
    request: Request,
    current_user: Annotated[dict, Depends(get_verified_user)],
):
    token = get_token(request)

    return await forward_request(
        USERS_URL + "/up_self",
        request,
        token,
    )
