import httpx
from pydantic import BaseModel, StrictStr
from fastapi import FastAPI, HTTPException
import os
from dotenv import load_dotenv

# Create a Pydantic model for the location
class Location(BaseModel):
    city: StrictStr # StrictStr enforces an input is a string and cannot be coerced into a String
    #country_code: str
    #state_code: str 

# Creates a new app using FastAPI
app = FastAPI() 

# Load environment variables from .env file and fetch the API key
load_dotenv()
API_KEY = os.getenv("API_KEY") 


# Creates a route to handle requesting weather data
@app.post("/weather")
def get_weather(city_model: Location): # Paramater takes a city of type Location (Pydantic model for type validation)
    # Set parameters for api request
    params = {'q': city_model.city, 'appid': API_KEY, 'units': 'metric', 'timeout': 5} 
    try:
        # Request weather data from the api
        weather_response = httpx.get("https://api.openweathermap.org/data/2.5/weather", params=params)
        weather_response.raise_for_status() # Raise exception for 400-599 responses
        data = weather_response.json() # Store response in JSON format
        # Extract neccessary data from the reponse and store in dict
        extracted_weather = {
            "weather": data["weather"], 
            "main": data["main"], 
            "visibility": data["visibility"], 
            "wind": data["wind"]} 
        return extracted_weather 
    except httpx.RequestError as exc: # Catch network errors e.g. no internet
        raise HTTPException(status_code=503, detail=f"An error occurred while requesting: {exc}.")
    except httpx.HTTPStatusError as exc: # Catch HTTP errors e.g. 404 for city not found
        if exc.response.status_code==404:
            raise HTTPException(status_code=404, detail=f"City name is unrecognised. Enter a valid city.")
        else: 
            raise HTTPException(status_code=exc.response.status_code, detail=f"error while requesting {exc.request.text}")
    except Exception as exc: # Catch anything else unexpected
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {exc}")