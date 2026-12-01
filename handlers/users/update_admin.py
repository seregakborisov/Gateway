from typing import Annotated

from fastapi import APIRouter, Depends, Request

from config import USERS_URL
from dependencies.verified import get_verified_user
from dependencies.check_admin import admin_only
from models.models import UserAdminSchema
from utils.forward_request import forward_request, get_token


router = APIRouter()


@router.put("/users/uppdate_admin")
async def users_update_admin(
    user_id: int,
    user_data: UserAdminSchema,
    request: Request,
    current_user: Annotated[dict, Depends(get_verified_user)],
):
    await admin_only(current_user)

    token = get_token(request)

    return await forward_request(
        USERS_URL + "/uppdate_admin",
        request,
        token,
    )
