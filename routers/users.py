from fastapi import APIRouter, HTTPException
from app.models.schemas import UserCreate, UserResponse
from typing import List

router = APIRouter()

# In-memory store (replace with DB later)
users_db: dict = {}
counter = 1


@router.post("/", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate):
    global counter
    new_user = UserResponse(id=counter, **user.model_dump())
    users_db[counter] = new_user
    counter += 1
    return new_user


@router.get("/", response_model=List[UserResponse])
def get_all_users():
    return list(users_db.values())


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]


@router.delete("/{user_id}")
def delete_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    del users_db[user_id]
    return {"message": f"User {user_id} deleted"}