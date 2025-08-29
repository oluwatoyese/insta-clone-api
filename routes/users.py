from fastapi import APIRouter, HTTPException
from sqlmodel import Session, select
from database import engine
from models import User
from schemas import UserCreate, UserLogin
from auth import hash_password, verify_password, create_token

router = APIRouter()

@router.post("/register")
def register(user: UserCreate):
    with Session(engine) as session:
        if session.exec(select(User).where(User.username == user.username)).first():
            raise HTTPException(status_code=400, detail="Username taken")
        new_user = User(username=user.username, hashed_password=hash_password(user.password))
        session.add(new_user)
        session.commit()
        return {"msg": "User created"}

@router.post("/login")
def login(user: UserLogin):
    with Session(engine) as session:
        db_user = session.exec(select(User).where(User.username == user.username)).first()
        if not db_user or not verify_password(user.password, db_user.hashed_password):
            raise HTTPException(status_code=401, detail="Invalid credentials")
        token = create_token({"sub": db_user.username})
        return {"access_token": token, "token_type": "bearer"}
