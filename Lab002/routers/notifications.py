from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/notifications", tags=["Notifications"])

class Notifications(BaseModel):
    id: int
    name: str

#list
@router.get("/")
def list():
    return {"message": "Notification not found"}

#get
@router.get("/{id}")
def get(id: int):
    return {"message": "Notification not found"}

#Create
@router.post("/")
def create(notification: Notifications):
    return {"message": "Notification not found"}

#Update
@router.put("/{id}")
def update(id: int, notification: Notifications):
    return {"message": "Notification not found"}

#Delete
@router.delete("/{id}")
def delete(id: int):
    return {"message": "Notification not found"}