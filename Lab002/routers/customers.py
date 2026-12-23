from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/customers", tags=["Customers"])

class Customers(BaseModel):
    id: int
    name: str

#list
@router.get("/")
def list():
    return {"message": "Customer not found"}

#get
@router.get("/{id}")
def get(id: int):
    return {"message": "Customer not found"}

#Create
@router.post("/")
def create(customer: Customers):
    return {"message": "Customer not found"}

#Update
@router.put("/{id}")
def update(id: int, customer: Customers):
    return {"message": "Customer not found"}

#Delete
@router.delete("/{id}")
def delete(id: int):
    return {"message": "Customer not found"}