from fastapi import APIRouter, Depends, HTTPException
from app.models.question import add_question, get_questions_by_user
from app.models.user import get_user_by_google_id
from app.utils.authentication import require_current_user

router = APIRouter()


def require_owner(user_id: int, user: dict):
    owner = get_user_by_google_id(user["uid"])
    if owner is None or owner["id"] != user_id:
        raise HTTPException(status_code=403, detail="Access denied")
    return owner["id"]


@router.post("/questions")
def create_question(user_id: int, question: str, options: str, correct_answer: str, user: dict = Depends(require_current_user)):
    add_question(require_owner(user_id, user), question, options, correct_answer)
    return {"message": "Question created successfully"}


@router.get("/questions/{user_id}")
def get_user_questions(user_id: int, user: dict = Depends(require_current_user)):
    questions = get_questions_by_user(require_owner(user_id, user))
    return {"questions": [dict(q) for q in questions]}
