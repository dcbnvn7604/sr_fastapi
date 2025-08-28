from fastapi import APIRouter

from sr.depends import UserRepoDep
from sr.exceptinon import SRException


router = APIRouter()

@router.get("/health")
def health():
    return

@router.get("/users")
def get_users(user_repo: UserRepoDep):
    return user_repo.all()


@router.get("/exception")
def exception():
    raise SRException("server error")
