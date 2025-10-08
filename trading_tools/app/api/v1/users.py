from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class User(BaseModel):
    id: int
    name: str
    email: str

users_db = [
    {"id": 1, "name": "John Doe", "email": "john@example.com"}
]

@router.get("/", response_model=list[User])
async def list_users():
    return users_db

@router.post("/", response_model=User)
async def create_user(user: User):
    users_db.append(user.dict())
    return user
