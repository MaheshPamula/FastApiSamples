from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


class Employee(BaseModel):
    id: int
    name: str
    salary: float
    department: str

# Temporary data
employees = []

# READ - All employees
@router.get("/")
def get_employees():
    return employees;

# READ - One employee
@router.get("/{employee_id}")
def get_employee(employee_id: int):
   for employee in employees:
        if employee.id == employee_id:
            return employee
        return {"message": "Employee not found"}

# CREATE
@router.post("/")
def create_employee(employee: Employee):
    employees.append(employee)
    return {
        "message": "Employee created",
        "employee": employee
    }

# UPDATE
@router.put("/{employee_id}")
def update_employee(employee_id: int, updated_employee: Employee):

    for index, employee in enumerate(employees):

        if employee.id == employee_id:
            employees[index] = updated_employee

            return {
                "message": "Employee updated",
                "employee": updated_employee
            }

    return {"message": "Employee not found"}


# DELETE
@router.delete("/{employee_id}")
def delete_employee(employee_id: int):

    for index, employee in enumerate(employees):

        if employee.id == employee_id:
            deleted_employee = employees.pop(index)

            return {
                "message": "Employee deleted",
                "employee": deleted_employee
            }

    return {"message": "Employee not found"}
