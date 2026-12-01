import httpx

from typing import Annotated

from fastapi import APIRouter, Form
from fastapi.responses import Response
from config import USERS_URL


router = APIRouter()


@router.post("/users/get_token")
async def login(
    username: Annotated[str, Form()],
    password: Annotated[str, Form()],
):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            USERS_URL + "/token",
            data={
                "username": username,
                "password": password,
            },
        )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type=response.headers.get("content-type"),
    )
