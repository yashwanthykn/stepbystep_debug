from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr


class PredictionResponse(BaseModel):
    label: str
    confidence: float
    valid_scan: bool = True
    message: Optional[str] = None
    
    
class PredictionResponse(BaseModel):
    """Response model for predictions."""
    label: str
    confidence: float


class UserCreate(BaseModel):
    """Schema for user registration."""
    email: EmailStr
    username: str
    password: str


class Userlogin(BaseModel):
    """Schema for user login."""
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """Schema for user response (excludes password)."""
    id: int
    email: str
    username: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    """Schema for JWT token response."""
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """Schema for decoded token data."""
    email: Optional[str] = None