import httpx
from pydantic import BaseModel
from fastapi import FastAPI

# Pydantic model for the location
class Location(BaseModel):
    city: str # validates that city has type string 

#class WeatherResponse(BaseModel):
    # blank for now 

# Creates a new app using FastAPI
app = FastAPI() 

# Creates a route to handle requesting weather data
@app.post("/weather")
def get_weather(city_model: Location): # Paramater takes a city of type Location (Pydantic model for type validation)
    # Set parameters for api request
    params = {'q': city_model.city, 'appid': 'b374e5eec874ea1b97c90ce1d8245527', 'units': 'metric'} 
    # Request weather data from the api and store in JSON format
    weather_response = httpx.get("https://api.openweathermap.org/data/2.5/weather", params=params).json()
    # Extract neccessary data from the api request and store in dict
    extracted_weather = {
        "weather": weather_response["weather"], 
        "main": weather_response["main"], 
        "visibility": weather_response["visibility"], 
        "wind": weather_response["wind"]} 
    # Return extracted weather data
    return extracted_weather 


    # To do:
    # 1. Secure API key using environment variables instead of hardcoding
    # 2. Add error handling: city names, api faliure/timeout
