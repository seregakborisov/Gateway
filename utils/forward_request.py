
import httpx
from pydantic import BaseModel
from fastapi import  Request

from fastapi.responses import Response

def get_token(request: Request) -> str:
    return request.headers["Authorization"].replace("Bearer ", "")

async def forward_request(
    url: str,
    request: Request,
    token: str = "",
):
    async with httpx.AsyncClient() as client:
        response = await client.request(
            method=request.method,
            url=url,
            params=request.query_params,
            content=await request.body(),
            headers={
                "Content-Type": request.headers.get("Content-Type", ""),
                **(
                    {"Authorization": "Bearer " + token}
                    if token else {}
                ),
            },
        )

    return Response(
        content=response.content,
        status_code=response.status_code,
        headers={
            "Content-Type": response.headers.get(
                "Content-Type", "application/json"
            )
        },
    )