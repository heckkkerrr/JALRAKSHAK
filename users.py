# users.py

from passlib.context import CryptContext
from pydantic import BaseModel, EmailStr, Field

# 1. Setup the hashing context using bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 2. Hashing utility functions
def verify_password(plain_password, hashed_password):
    """Verifies a plain password against a hashed one."""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    """Hashes a plain password."""
    return pwd_context.hash(password)

# 3. Pydantic Models for user data validation
class UserSchema(BaseModel):
    username: str = Field(...)
    email: EmailStr = Field(...)
    # --- ADD THIS CHANGE ---
    password: str = Field(..., max_length=72) # Enforce the 72 character limit

    class Config:
        json_schema_extra = {
            "example": {
                "username": "johndoe",
                "email": "johndoe@example.com",
                "password": "a-strong-but-not-too-long-password"
            }
        }