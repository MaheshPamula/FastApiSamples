from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/payments", tags=["Payments"])

class Payments(BaseModel):
    id: int
    name: str

#list
@router.get("/")
def list():
    return {"message": "Payment not found"}

#get
@router.get("/{id}")
def get(id: int):
    return {"message": "Payment not found"}

#Create
@router.post("/")
def create(payment: Payments):
    return {"message": "Payment not found"}

#Update
@router.put("/{id}")
def update(id: int, payment: Payments):
    return {"message": "Payment not found"}

#Delete
@router.delete("/{id}")
def delete(id: int):
    return {"message": "Payment not found"}