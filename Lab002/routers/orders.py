from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/orders", tags=["Orders"])

class Orders(BaseModel):
    id: int
    name: str

#list
@router.get("/")
def list():
    return {"message": "Order not found"}

#get
@router.get("/{id}")
def get(id: int):
    return {"message": "Order not found"}

#Create
@router.post("/")
def create(order: Orders):
    return {"message": "Order not found"}

#Update
@router.put("/{id}")
def update(id: int, order: Orders):
    return {"message": "Order not found"}

#Delete
@router.delete("/{id}")
def delete(id: int):
    return {"message": "Order not found"}