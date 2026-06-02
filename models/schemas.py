from pydantic import BaseModel, EmailStr
from typing import Optional


# --- User Schemas ---
class UserCreate(BaseModel):
    name: str
    email: str
    age: Optional[int] = None


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    age: Optional[int] = None

    class Config:
        from_attributes = True


# --- Service Schemas ---
class ServiceRequest(BaseModel):
    service_name: str
    description: Optional[str] = None


class ServiceResponse(BaseModel):
    id: int
    service_name: str
    description: Optional[str]
    status: str