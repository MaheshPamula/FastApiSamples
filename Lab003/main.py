from fastapi import FastAPI

from routers import employees

app = FastAPI(title="Lab 003", description="Some description", version="1.0.0")

app.include_router(employees.router)

@app.get("/")
def home():
    return {
        "message": "My FastAPI Application"
    }