from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict

from sr.depends import CategoryRepoDep, RawRepoDep, UserRepoDep


router = APIRouter()

@router.get("/health")
def health():
    return


@router.get("/users")
def get_users(user_repo: UserRepoDep):
    return user_repo.all()


class ProductJson(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    description: str


class CategoryJson(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    description: str
    products: list[ProductJson] = []


class ReslationResponse(BaseModel):
    categories: list[CategoryJson]


@router.get("/lazy")
def lazy(category_repo: CategoryRepoDep):
    return ReslationResponse(categories=category_repo.all())


@router.get("/eager")
def eager(category_repo: CategoryRepoDep):
    return ReslationResponse(categories=category_repo.eager())


@router.get("/sql")
def sql(raw_repo: RawRepoDep):
    result = raw_repo.sql()
    return [
        {
            "id": r.id,
            "count": r.count
        }
        for r in result
    ]
