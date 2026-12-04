from typing import Annotated

from fastapi import APIRouter, Depends, Request


from dependencies.verified import get_verified_user
from utils.forward_request import forward_request, get_token
from config import USERS_URL


router = APIRouter()


@router.post("/users/self")
async def users_self(
    request: Request,
    current_user: Annotated[dict, Depends(get_verified_user)],
):
    token = get_token(request)

    return await forward_request(
        USERS_URL + "/self",
        request,
        token,
    )
