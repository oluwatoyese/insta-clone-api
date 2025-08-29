from fastapi import APIRouter, Depends
from models import Comment
from schemas import CommentCreate
from sqlmodel import Session
from database import engine
from dependencies import get_current_user

router = APIRouter()

@router.post("/photos/{photo_id}/comment")
def comment_on_photo(photo_id: int, comment: CommentCreate, user=Depends(get_current_user)):
    with Session(engine) as session:
        new_comment = Comment(body=comment.body, user_id=user.id, photo_id=photo_id)
        session.add(new_comment)
        session.commit()
        return new_comment
