from typing import Annotated

from fastapi import APIRouter, Depends

from dependencies.verified import get_verified_user


router = APIRouter()

@router.get("/check_auth")
async def check_auth(
    current_user: Annotated[dict, Depends(get_verified_user)],
):
    return current_user
