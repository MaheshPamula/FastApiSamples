from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/reviews", tags=["Reviews"])

class Reviews(BaseModel):
    id: int
    name: str

#list
@router.get("/")
def list():
    return {"message": "Review not found"}

#get
@router.get("/{id}")
def get(id: int):
    return {"message": "Review not found"}

#Create
@router.post("/")
def create(review: Reviews):
    return {"message": "Review not found"}

#Update
@router.put("/{id}")
def update(id: int, review: Reviews):
    return {"message": "Review not found"}

#Delete
@router.delete("/{id}")
def delete(id: int):
    return {"message": "Review not found"}