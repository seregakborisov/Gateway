from fastapi import FastAPI,HTTPException

async def teacher_or_admin(current_user: dict):
    if current_user["role"] not in ("Teacher", "Admin"):
        raise HTTPException(
            status_code=403,
            detail="Недостаточно прав",
        )