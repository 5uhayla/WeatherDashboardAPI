import httpx
from pydantic import BaseModel
from fastapi import FastAPI

class Weather(BaseModel):
    city: str 

app = FastAPI()

@app.get("/weather")
def put_city(city: str):
    return city

#json_str = # api data
#weather = Weather.parse_raw(json_str)

params = {'q': London, 'appid': 'b374e5eec874ea1b97c90ce1d8245527', 'units': 'metric'} #replace London w city
api_response = httpx.get("https://api.openweathermap.org/data/2.5/weather", params=params)
data = api_response.json() # api data in dictionary format
