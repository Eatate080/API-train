from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(unique=None, index=True)
    password: str

class Follow(SQLModel, table=True):
    id: Optional[int]=Field(default=None, primary_key=True)
    follower_id: str
    followee_id: str
    status: str = "pending"

class Message(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    sender_id: str
    content: str
    created_at: datetime = Field(default_factory=datetime.now)

