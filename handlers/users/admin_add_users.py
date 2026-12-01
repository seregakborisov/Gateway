from typing import Annotated

from fastapi import APIRouter, Depends, Request

from config import USERS_URL
from dependencies.verified import get_verified_user
from dependencies.check_admin import admin_only
from models.models import AddUserSchema
from utils.forward_request import forward_request, get_token


router = APIRouter()


@router.post("/users/user_add")
async def users_add(
    user_data: AddUserSchema,
    request: Request,
    current_user: Annotated[dict, Depends(get_verified_user)],
):
    await admin_only(current_user)

    token = get_token(request)

    return await forward_request(
        USERS_URL + "/user_add",
        request,
        token,
    )
