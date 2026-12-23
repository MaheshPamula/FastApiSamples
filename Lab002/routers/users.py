from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/users", tags=["Users"])

class User(BaseModel):
    id: int
    name: str

# Temporary data
users = []

# READ - All products
@router.get("/")
def get_users():
    return users

# READ - One product
@router.get("/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user.id == user_id:
            return user
        return {"message": "User not found"}

# CREATE
@router.post("/")
def create_user(user: User):
    users.append(user)
    return {
        "message": "User created",
        "user": user
    }
    
    # UPDATE
@router.put("/{user_id}")
def update_user(user_id: int, updated_user: User):

    for index, user in enumerate(users):

        if user.id == user_id:
            users[index] = updated_user

            return {
                "message": "User updated",
                "product": updated_user
            }

    return {"message": "User not found"}


# DELETE
@router.delete("/{user_id}")
def delete_user(user_id: int):

    for index, user in enumerate(users):

        if user.id == user_id:
            deleted_user = users.pop(index)

            return {
                "message": "Product deleted",
                "product": deleted_user
            }

    return {"message": "Product not found"}

