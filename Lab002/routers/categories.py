from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/categories", tags=["Categories"])

class Categories(BaseModel):
    id: int
    name: str

#list
@router.get("/")
def list():
    return {"message": "Category not found"}

#get
@router.get("/{id}")
def get(id: int):
    return {"message": "Category not found"}

#Create
@router.post("/")
def create(category: Categories):
    return {"message": "Category not found"}

#Update
@router.put("/{id}")
def update(id: int, category: Categories):
    return {"message": "Category not found"}

#Delete
@router.delete("/{id}")
def delete(id: int):
    return {"message": "Category not found"}