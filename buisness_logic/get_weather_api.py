import requests
from models.weather import LocationAPIRequest, WeatherLocationAPIResponse

def get_data_external_api(location_data: LocationAPIRequest) -> WeatherLocationAPIResponse:
    #Documenting the api address to get the location longitude and latitudes and the weather api to get the current weather temperature, humidity and wind speed
    url_location = "https://geocoding-api.open-meteo.com/v1/search"
    url_weather = "https://api.open-meteo.com/v1/forecast"

    try:
        location_param = {
            "name": f"{location_data.district}, {location_data.province}",
            "countryCode": location_data.countryCode,
            "count": 1
        }

        location_response = requests.get(
            url_location,
            params=location_param,
            timeout=10
        )
        location_response.raise_for_status()
        location_api = location_response.json()
        print(location_api)

        #Write a test to check whether we get valid location data
        if not location_api.get("results"):
            raise ValueError("Location Not Found")

        location = location_api["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        weather_param = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
            "timezone": "auto"
        }
        weather_response = requests.get(url_weather, params= weather_param, timeout=10)
        weather_response.raise_for_status()
        weather_api = weather_response.json()


        # Extract current weather information
        current_weather = weather_api["current"]
        # print(current_weather)

        if not current_weather:
            raise ValueError("Weather data not available for this location")

        # 2. Check that all required metrics exist and are not None
        required_fields = ("temperature_2m", "relative_humidity_2m", "wind_speed_10m")
        if any(current_weather.get(field) is None for field in required_fields):
            raise ValueError("Incomplete weather metrics returned by API")

        # Return the needed data to store in the database
        return WeatherLocationAPIResponse(
            district_name=location_data.district,
            province=location_data.province,
            country_code=location_data.countryCode,
            latitude=latitude,
            longitude=longitude,
            altitude=location.get("elevation"),
            current_temperature=current_weather["temperature_2m"],
            humidity=current_weather["relative_humidity_2m"],
            wind_speed=current_weather["wind_speed_10m"],
            record_time=current_weather["time"]
        )
        

    except requests.RequestException as e:
        raise RuntimeError(f"External API Request failed: {e}") from e



