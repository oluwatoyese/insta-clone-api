from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class PhotoCreate(BaseModel):
    caption: str

class CommentCreate(BaseModel):
    body: str
