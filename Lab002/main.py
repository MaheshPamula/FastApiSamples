from fastapi import FastAPI

from routers import employees
from routers import products
from routers import users
from routers import departments
from routers import customers
from routers import orders
from routers import categories
from routers import payments
from routers import reviews
from routers import authentication
from routers import notifications



app = FastAPI(title="Lab 002", description="Some description", version="1.0.0")

app.include_router(employees.router)
app.include_router(products.router)
app.include_router(users.router)
app.include_router(departments.router)
app.include_router(customers.router)
app.include_router(orders.router)
app.include_router(categories.router)
app.include_router(payments.router)
app.include_router(reviews.router)
app.include_router(authentication.router)
app.include_router(notifications.router)


@app.get("/")
def home():
    return {
        "message": "My FastAPI Application"
    }