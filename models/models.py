from pydantic import BaseModel

class UserSchema(BaseModel):
    """Модель пользователя"""
    username: str
    password: str


class AddUserSchema(BaseModel):
    """Модель добаваления пользователя"""
    username: str
    password: str
    is_active: bool = True
    is_admin: bool = False
    balance: float = 0
    role: str


class UserUpdateSchema(BaseModel):
    """Модель обновления имени"""
    username: str | None = None


class UserAdminSchema(BaseModel):
    """Модель обновления пользователя администратором"""
    username: str | None = None
    is_active: bool | None = None
    is_admin: bool | None = None
    balance: float | None = None

class LessonCreate(BaseModel):
    """Модель уроков"""
    name: str
    mentor_id: int
    description: str | None = None
    is_active: bool = True
