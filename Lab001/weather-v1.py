from fastapi import FastAPI
import requests

app = FastAPI( title="Weather API ", description="My first FastAPI weather", version="2.0.0" )


@app.get("/")
def home():
    return {"message": "Weather API"}


@app.get("/weather")
def weather(city: str):

    url = f"https://wttr.in/{city}?format=j1"

    response = requests.get(url)

    data = response.json()

    current = data["current_condition"][0]

    return {
        "city": city,
        "temperature": current["temp_C"],
        "humidity": current["humidity"],
        "condition": current["weatherDesc"][0]["value"]
    }