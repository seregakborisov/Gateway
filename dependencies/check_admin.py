from fastapi import FastAPI,HTTPException

async def admin_only(current_user: dict):
    if current_user["role"] != "Admin":
        raise HTTPException(
            status_code=403,
            detail="Недостаточно прав",
        )