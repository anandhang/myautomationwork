from pydantic import BaseModel, EmailStr, Field

class UserContract(BaseModel):
    id: int
    username: str = Field(..., min_length=3)
    email: EmailStr
    
    class Config:
        extra = "ignore"
