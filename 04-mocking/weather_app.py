import json
from urllib.request import urlopen


# Calls the (fake) weather API and returns the parsed JSON. In a real app
# you'd typically use the `requests` library; we're using stdlib `urllib`
# here so requirements.txt can stay at just `pytest`.
def fetch_weather(city):
    url = f"https://api.example.com/weather?city={city}"
    response = urlopen(url)
    return json.loads(response.read())


# Returns just the temperature in Celsius from the API response.
def get_temperature(city):
    return fetch_weather(city)["temp_celsius"]


# Bring a jacket if it's below 15°C.
def should_bring_jacket(city):
    return get_temperature(city) < 15
