from fastapi import APIRouter
from pydantic import BaseModel, model_validator
from datetime import date

from sr.depends import UserRepoDep
from sr.exceptinon import SRException, SRValueError, SRRequestValidationError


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


class SRObject(BaseModel):
    number: int
    date: date


class ValidateRequest(BaseModel):
    start_date: date
    end_date: date
    object: SRObject

    username: str

    @model_validator(mode='after')
    def validate_date_range(self):
        if self.start_date > self.end_date:
            raise SRValueError('Start date must be before to end date', field="end_date")
        
        return self

@router.post("/validate")
def validate(request: ValidateRequest, user_repo: UserRepoDep):
    if user_repo.exist(request.username):
        raise SRRequestValidationError("body.username", "User exists")
    return
