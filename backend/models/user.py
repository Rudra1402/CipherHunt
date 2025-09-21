from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import bcrypt

class User(BaseModel):
    firstName: str
    lastName: str
    username: str
    email: str
    isEmailVerified: bool = False
    password: str
    profileUrl: Optional[str] = None
    score: int = 0
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    updatedAt: datetime = Field(default_factory=datetime.utcnow)

    def hash_password(self):
        self.password = bcrypt.hashpw(self.password.encode(), bcrypt.gensalt()).decode()

    def verify_password(self, plain_password: str) -> bool:
        return bcrypt.checkpw(plain_password.encode(), self.password.encode())

    def to_item(self):
        return {
            "firstName": self.firstName,
            "lastName": self.lastName,
            "username": self.username,
            "email": self.email,
            "password": self.password,
            "createdAt": self.createdAt.isoformat(),
            "updatedAt": self.updatedAt.isoformat(),
        }

    @classmethod
    def from_item(cls, item: dict):
        return cls(**item)
    
class RegisterRequest(BaseModel):
    firstName: str
    lastName: str
    username: str
    email: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str