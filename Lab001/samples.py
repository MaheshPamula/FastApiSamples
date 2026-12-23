from fastapi import FastAPI
import requests

app = FastAPI(
    title="Custom API",
    description="My first FastAPI weather",
    version="2.0.0"
)

# 1. Home API
@app.get("/")
def home():
    return {"message": "Hello World"}

# 2. About API
@app.get("/about")
def about():
    return {
        "name": "Mahesh",
        "course": "MCA",
        "skill": "Python",
        "age": 28,
        "address": {
            "city": "Guntur",
            "state": "AP"
        }
    }

# 3. Students API  
@app.get("/students")
def students():
    student_list = [
        {"id": 1, "name": "Ravi"},
        {"id": 2, "name": "Suresh"},
        {"id": 3, "name": "Mahesh"}
    ]    
    return student_list

# 4. Student by ID
@app.get("/student/{student_id}")
def get_student(student_id: int):
    student_list = [
            {"id": 1, "name": "Ravi"},
            {"id": 2, "name": "Suresh"},
            {"id": 3, "name": "Mahesh"}
        ]
    
    for student in student_list:
        if student["id"] == student_id:
            return student

    return {"message": "Student not found"}

# 5. Weather API
@app.get("/weather")
def weather(city: str):
    return {
        "city": city,
        "temperature": 30,
        "condition": "Sunny"
    }
    
# 6. Query Parameter    
@app.get("/search")
def search(name: str):
    return {"search": name}