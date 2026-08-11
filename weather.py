import requests


def get_coordinates(city):

    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1
    }

    response = requests.get(url, params=params)

    data = response.json()

    if "results" not in data:
        return None

    location = data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]

    return latitude, longitude



def get_weather(city):

    coordinates = get_coordinates(city)

    if coordinates is None:
        return "City not found."

    latitude, longitude = coordinates


    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True
    }


    response = requests.get(url, params=params)

    data = response.json()

    weather = data["current_weather"]

    temperature = weather["temperature"]
    wind_speed = weather["windspeed"]


    return f"Weather in {city}: {temperature}°C, wind speed {wind_speed} km/h"



if __name__ == "__main__":

    city = input("Enter city: ")

    print(get_weather(city))