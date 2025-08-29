from fastapi import APIRouter, UploadFile, File, Depends
from models import Photo
from sqlmodel import Session
from database import engine
from dependencies import get_current_user

router = APIRouter()

@router.post("/upload")
def upload_photo(caption: str, file: UploadFile = File(...), user=Depends(get_current_user)):
    # Save file locally (or integrate with cloud storage)
    file_path = f"uploads/{file.filename}"
    with open(file_path, "wb") as f:
        f.write(file.file.read())

    with Session(engine) as session:
        photo = Photo(url=file_path, caption=caption, user_id=user.id)
        session.add(photo)
        session.commit()
        return photo
