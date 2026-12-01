from typing import Annotated

import httpx
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from config import USERS_URL


bearer_scheme = HTTPBearer()

async def get_verified_user(
    credentials: Annotated[
        HTTPAuthorizationCredentials,
        Depends(bearer_scheme),
    ],
):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            USERS_URL + "/self",
            headers={
                "Authorization": "Bearer " + credentials.credentials
            },
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=response.status_code,
            detail=response.json().get("detail", "Ошибка авторизации"),
        )

    return response.json()