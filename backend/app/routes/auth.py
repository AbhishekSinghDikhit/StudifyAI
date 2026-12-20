from fastapi import APIRouter, Depends
from app.models.user import create_user, get_user_by_google_id
from app.utils.authentication import require_current_user

router = APIRouter()


@router.post("/auth/login")
def login(user: dict = Depends(require_current_user)):
    uid = user["uid"]
    create_user(uid, user.get("name"), user.get("email"), user.get("picture"))
    saved = get_user_by_google_id(uid)
    return {"message": "User logged in successfully", "user": dict(saved)}
