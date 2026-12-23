from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/departments", tags=["Departments"])


class Departments(BaseModel):
    id: int
    name: str


departments = []


# list
@router.get("/")
def get_departments():
    return departments


# get
@router.get("/{department_id}")
def get_department(department_id: int):
    return {"message": "department not found"}


# CREATE
@router.post("/")
def create_department(department: Departments):
    departments.append(department)
    return {"message": "Department created", "product": department}


# UPDATE
@router.put("/{department_id}")
def update_department(department_id: int, updated_department: Departments):
    for index, department in enumerate(departments):
        if department.id == department_id:
            departments[index] = updated_department
            return {"message": "Department updated", "department": updated_department}
    return {"message": "Product not found"}


# DELETE
@router.delete("/department id}")
def delete_department(department_id: int):
    for index, department in enumerate(departments):
        if department.id == department_id:
            deleted_department = departments.pop(index)
            return {"message": "Department deleted", "department": deleted_department}
    return {"message": "Product not found"}
