from pydantic import BaseModel, ConfigDict, EmailStr

class RoleBase(BaseModel):
    name: str
    description: str | None = None

class RoleCreate(RoleBase):
    pass

class RoleRead(RoleBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
