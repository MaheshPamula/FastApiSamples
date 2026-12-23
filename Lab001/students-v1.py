from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Student Model
class Student(BaseModel):
    id: int
    name: str
    age: int
    standard: str

# Temporary data
students = []

# CREATE
@app.post("/students")
def create_student(student: Student):
    students.append(student)
    return {
        "message": "Student created",
        "student": student
    }

# READ - All students
@app.get("/students")
def get_students():
    return students

# READ - One student
@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student.id == student_id:
            return student
    return {"message": "Student not found"}

# UPDATE
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    for index, student in enumerate(students):
        if student.id == student_id:
            students[index] = updated_student
        return {
            "message": "Student updated",
            "student": updated_student
        }
    return {"message": "Student not found"}

# DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student.id == student_id:
            deleted_employee = students.pop(index)
            return {
                "message": "Student deleted",
                "student": deleted_employee
            }
    return {"message": "Student not found"}
