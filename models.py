from sqlmodel import SQLModel, Field
from typing import Optional

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    hashed_password: str

class Photo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    url: str
    caption: Optional[str]
    user_id: int = Field(foreign_key="user.id")

class Comment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    body: str
    user_id: int = Field(foreign_key="user.id")
    photo_id: int = Field(foreign_key="photo.id")
