import requests
import json

def get_weather(city_name, latitude, longitude):
    """Fetch current weather for any location."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        weather = response.json()["current_weather"]
        
        print(f"\n📍 Weather in {city_name}:")
        print(f"  Temperature: {weather['temperature']}°C")
        print(f"  Wind Speed:  {weather['windspeed']} km/h")
        print(f"  Time: {weather['time']}")
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to get weather for {city_name}: {e}")
    except KeyError as e:
        print(f"📄 Missing key in response: {e}")


# Test with multiple cities
get_weather("Rockville, MD", 39.08, -77.15)
get_weather("New York, NY", 40.71, -74.01)
get_weather("Hyderabad, India", 17.38, 78.47)