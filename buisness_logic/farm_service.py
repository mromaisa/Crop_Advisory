from sqlalchemy.orm import Session
from fastapi import Depends
from models.weather import LocationAPIRequest
from buisness_logic.get_weather_api import get_data_external_api

def farm_service(farm_data, farmer_id: int, db: Session):
    #Prepare the data to be forwarded to the weather_api function
    location_data = LocationAPIRequest(
        district=farm_data.district,
        province=farm_data.province,
        countryCode="PK"
    )

    # Fetch the data using the weather api
    weather_location_result = get_data_external_api(location_data=location_data)

    print(weather_location_result)
