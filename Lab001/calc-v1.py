from fastapi import FastAPI

app = FastAPI( title="Calculator API", description="My first FastAPI calculator", version="1.0.0" )

@app.get("/")
def add():
    return {"message": "Hello World"}

@app.get("/add")
def add(a:int, b:int):
    return calculate("add",a, b)

@app.get("/sub")
def sub(a:int, b:int):
    return calculate("sub",a, b)

@app.get("/mul")
def mul(a:int, b:int):
    return calculate("mul",a, b)

@app.get("/div")
def div(a:int, b:int):
    return calculate("div",a, b)

def calculate(mode: str, a: int, b:int):
    print(mode, a, b)
    match mode:
        case "add":
            return a + b
        case "sub":
            return a - b
        case "mul":
            return a * b
        case "div":
            return a / b
        case _:
            return "invalid"