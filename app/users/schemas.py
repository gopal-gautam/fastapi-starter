from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime


class UserUpdate(BaseModel):
    email: EmailStr | None = None


class UserResponse(BaseModel):
    id: int
    email: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
