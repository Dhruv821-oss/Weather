import os
import requests
from dotenv import load_dotenv
 
load_dotenv()
 
KEY = os.getenv("ACCUWEATHER_API_KEY")
BASE = "https://dataservice.accuweather.com"
 
 
def api(endpoint, **params):
    r = requests.get(
        BASE + endpoint,
        params={"apikey": KEY, **params},
        timeout=15
    )
    r.raise_for_status()
    return r.json()
 
 
# New function to fetch latitude and longitude
def get_coordinates(location):
    latitude = location["GeoPosition"]["Latitude"]
    longitude = location["GeoPosition"]["Longitude"]
 
    return latitude, longitude
 
 
def main():
    if not KEY:
        print("API key missing. Check your .env file.")
        return
 
    city = input("Which city and country? ").strip()
 
    if not city:
        print("Enter a valid city.")
        return
 
    try:
        locations = api("/locations/v1/search", q=city)
 
        if not locations:
            print("Location not found.")
            return
 
        country = (
            city.rsplit(",", 1)[-1].strip().casefold()
            if "," in city else ""
        )
 
        location = next(
            (
                x for x in locations
                if x["Country"]["EnglishName"].casefold() == country
            ),
            locations[0]
        )
 
        # Fetch latitude and longitude
        latitude, longitude = get_coordinates(location)
 
        # Fetch weather
        weather = api(
            f"/currentconditions/v1/{location['Key']}",
            details="true"
        )[0]
 
        print(
            f"\nWeather: {location['LocalizedName']}, "
            f"{location['Country']['EnglishName']}"
        )
 
        print(f"Latitude: {latitude}")
        print(f"Longitude: {longitude}")
 
        print(f"Condition: {weather['WeatherText']}")
        print(f"Temperature: {weather['Temperature']['Metric']['Value']} °C")
        print(f"Feels like: {weather['RealFeelTemperature']['Metric']['Value']} °C")
        print(f"Humidity: {weather['RelativeHumidity']}%")
        print(f"Wind: {weather['Wind']['Speed']['Metric']['Value']} km/h")
        print(f"UV: {weather['UVIndex']}")
 
    except requests.RequestException as e:
        print("API Error:", e)
 
    except (IndexError, KeyError, TypeError):
        print("Could not retrieve weather information.")
 
 
if __name__ == "__main__":
    main()
