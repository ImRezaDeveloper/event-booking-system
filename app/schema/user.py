from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserBase(BaseModel):
    username: str
    email: EmailStr


class UserCreate(UserBase):
    hashed_password: str
    roles: list[str] = Field(default_factory=lambda: ["user"])


class UserUpdate(UserBase):
    hashed_password: str | None = None
    # roles: List[str] | None = None


class UserResponse(UserBase):
    id: UUID
    roles: list[str] = Field(default_factory=lambda: ["user"])
    # is_acitve: bool
    model_config = ConfigDict(from_attributes=True)
