from fastapi import APIRouter,HTTPException
from pydantic import BaseModel

import pandas as pd
import numpy as np

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)
CSV_FILE = "employees.csv"


class Employee(BaseModel):
    id: int
    name: str
    salary: float
    department: str

# Temporary data
employees = []

# GET - all employees
@router.get("/")
def get_employees():

    df = get_csv_data()

    return df.to_dict(orient="records")


# GET - employee by ID
@router.get("/{employee_id}")
def get_employee(employee_id: int):

    df = get_csv_data()

    employee = df[df["id"] == employee_id]

    if employee.empty:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee.to_dict(orient="records")[0]


# POST - create employee
@router.post("/")
def create_employee(employee: Employee):

    df = get_csv_data()

    # Generate new ID using NumPy
    if df.empty:
        new_id = 1
    else:
        new_id = int(np.max(df["id"])) + 1

    new_employee = pd.DataFrame([{
        "id": new_id,
        "name": employee.name,
        "salary": employee.salary,
        "department": employee.department
    }])

    df = pd.concat([df, new_employee], ignore_index=True)

    df.to_csv(CSV_FILE, index=False)

    return {
        "message": "Employee created",
        "employee": new_employee.to_dict(orient="records")[0]
    }


# PUT - update employee
@router.put("/{employee_id}")
def update_employee(
    employee_id: int,
    employee: Employee
):

    df = get_csv_data()

    index = df.index[df["id"] == employee_id].tolist()

    if not index:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    index = index[0]

    df.loc[index, "name"] = employee.name
    df.loc[index, "salary"] = employee.salary
    df.loc[index, "department"] = employee.department

    df.to_csv(CSV_FILE, index=False)

    return {
        "message": "Employee updated"
    }


# DELETE - delete employee
@router.delete("/{employee_id}")
def delete_employee(employee_id: int):

    df = get_csv_data()

    if employee_id not in df["id"].values:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    df = df[df["id"] != employee_id]

    df.to_csv(CSV_FILE, index=False)

    return {
        "message": "Employee deleted"
    }

def get_csv_data():
    return pd.read_csv(CSV_FILE)

