from typing import List
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field, ConfigDict


class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str
    roles: List[str] = Field(default_factory=lambda: ["user"])


class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = None
    # roles: List[str] | None = None


class UserResponse(UserBase):
    id: UUID
    roles: List[str] = Field(default_factory=lambda: ["user"])

    model_config = ConfigDict(from_attributes=True)