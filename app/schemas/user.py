from pydantic import BaseModel, ConfigDict, EmailStr

from app.schemas.role import RoleRead


class UserBase(BaseModel):
    email: EmailStr
    full_name: str | None = None


class UserCreate(UserBase):
    password: str
    role_id: int | None = None

class UserUpdate(BaseModel):
    email: EmailStr | None = None
    full_name: str | None = None
    password: str | None = None
    role_id: int | None = None

class UserRead(UserBase):
    id: int
    role_id: int | None = None
    role: RoleRead | None = None

    model_config = ConfigDict(from_attributes=True)
