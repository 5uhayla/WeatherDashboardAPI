import httpx
from pydantic import BaseModel
from fastapi import FastAPI

class CityRequest(BaseModel):
    city: str 

#class WeatherResponse(BaseModel):
    # blank for now 

app = FastAPI()

@app.post("/weather")
def get_weather(city_model: CityRequest):
    params = {'q': city_model.city, 'appid': 'b374e5eec874ea1b97c90ce1d8245527', 'units': 'metric'} # set parameters for api request
    weather_response = httpx.get("https://api.openweathermap.org/data/2.5/weather", params=params) # request weather data from the api
    return weather_response.json() # return the weather data in JSON format

#json_str = # API data
#weather = Weather.parse_raw(json_str)
