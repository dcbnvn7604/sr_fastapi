from fastapi import APIRouter

from sr.depends import UserRepoDep


router = APIRouter()

@router.get("/health")
def health():
    return

@router.get("/users")
def get_users(user_repo: UserRepoDep):
    return user_repo.all()
