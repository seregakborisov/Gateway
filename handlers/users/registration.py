from fastapi import APIRouter, Request

from models.models import UserSchema
from utils.forward_request import forward_request
from config import USERS_URL

router = APIRouter()

@router.post("/users/registration")
async def registration(
    user_data: UserSchema,
    request: Request,
):
    return await forward_request(
        USERS_URL + "/registration",
        request,
    )
