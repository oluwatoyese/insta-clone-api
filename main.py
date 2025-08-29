from fastapi import FastAPI
from database import init_db
from routes import users, photos, comments

app = FastAPI()

init_db()
app.include_router(users.router)
app.include_router(photos.router)
app.include_router(comments.router)
