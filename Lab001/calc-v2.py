from enum import Enum

from fastapi import FastAPI

app = FastAPI( title="Calculator API ", description="My first FastAPI calculator", version="2.0.0" )

class Mode(str, Enum): 
    a = "a" 
    s = "s" 
    m = "m" 
    d = "d"
    
@app.get("/")
def calculate(mode: Mode, a:int, b:int):
    return calc(mode,a, b)

def calc(mode: Mode, a: int, b:int):
    print(mode, a, b)
    match mode:
        case "a":
            return a + b
        case "s":
            return a - b
        case "m":
            return a * b
        case "d":
            return a / b
        case _:
            return "invald"