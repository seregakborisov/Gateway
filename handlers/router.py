from fastapi import APIRouter
from .users.registration import router as r2

router = APIRouter()

router.include_router(r2)
