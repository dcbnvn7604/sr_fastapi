from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from sqlalchemy.exc import NoResultFound

from sr.depends import UserRepoDep, CurrentUser, CurrentAdmin
from sr.security import verify_password, create_token


router = APIRouter()

@router.get("/health")
def health():
    return

@router.get("/users")
def get_users(user_repo: UserRepoDep):
    return user_repo.all()


class AuthenRequest(BaseModel):
    username: str
    password: str


class AuthenResponse(BaseModel):
    token: str


@router.post("/authen")
def authen(user_repo: UserRepoDep, data: AuthenRequest):
    try:
        user = user_repo.user(data.username)
    except NoResultFound:
        raise HTTPException(status_code=400)

    if not verify_password(data.password, user.password):
        raise HTTPException(status_code=400)
    
    return AuthenResponse(token=create_token(user.username))

@router.get("/secure")
def secure(user: CurrentUser):
    return


@router.get("/admin")
def admin(user: CurrentAdmin):
    return
