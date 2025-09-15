import requests

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),  '..')))

from utils.generate_jwt import generate_jwt

api_host = "nt4nmt4pgp.re.qweatherapi.com"

def get_city_code(city: str) -> str:
    """Get city code for a given city."""
    url = f"https://{api_host}/geo/v2/city/lookup?location={city}"
    headers = {
        "Authorization": f"Bearer {generate_jwt()}"
    }
    response = requests.get(url=url, headers=headers)
    # print(response.json())
    city_code = response.json()["location"][0]["id"]
    return city_code

def get_weather(city: str) -> str:  
    """Get weather for a given city."""
    # Get the city code
    city_code = get_city_code(city)

    url = f"https://{api_host}/v7/weather/now?location={city_code}"
    headers = {
        "Authorization": f"Bearer {generate_jwt()}"
    }
    response = requests.get(url=url, headers=headers)
    # print(response.json())
    return response.json()['now']

if __name__ == "__main__":
    get_city_code("广东")