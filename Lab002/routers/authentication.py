from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/authentication", tags=["Authentications"])

class Authentications(BaseModel):
    id: int
    name: str

#list
@router.get("/")
def list():
    return {"message": "Authentication not found"}

#get
@router.get("/{id}")
def get(id: int):
    return {"message": "Authentication not found"}

#Create
@router.post("/")
def create(Authentication: Authentications):
    return {"message": "Authentication not found"}

#Update
@router.put("/{id}")
def update(id: int, Authentication: Authentications):
    return {"message": "Authentication not found"}

#Delete
@router.delete("/{id}")
def delete(id: int):
    return {"message": "Authentication not found"}