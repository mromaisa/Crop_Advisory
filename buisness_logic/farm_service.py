
from sqlalchemy.orm import Session

from schema.weather import LocationAPIRequest, WeatherRequest
from schema.location import locationCreate
from schema.Farm import FarmCreationFarmService
from models.model import Farmer
from buisness_logic.get_weather_api import get_data_external_api

from crud.weather import (
    update_location_data,
    update_weather_data,
    create_farm
)


def farm_service(
    farm_data: LocationAPIRequest,
    farmer: Farmer,
    farm: FarmCreationFarmService,
    season_id: int,
    db: Session
):
    try:
        # 1. Prepare API request
        location_data = LocationAPIRequest(
            district=farm_data.district,
            province=farm_data.province,
            countryCode="PK"
        )

        # 2. Fetch external data
        weather_location_result = get_data_external_api(
            location_data=location_data
        )

        # 3. Prepare location schema
        location = locationCreate(
            village_name=farm_data.village_name,
            district=weather_location_result.district_name,
            province=weather_location_result.province,
            latitude=weather_location_result.latitude,
            longitude=weather_location_result.longitude,
            altitude=weather_location_result.altitude
        )

        # 4. Create or retrieve location
        updated_location = update_location_data(
            db=db,
            location_data=location
        )

        # 5. Create farm using ORM relationships
        farm_record = create_farm(
            db=db,
            farm_data=farm,
            farmer=farmer,
            location=updated_location
        )

        # 6. Prepare weather schema
        weather_data = WeatherRequest(
            location_id=updated_location.location_id,
            season_id=season_id,
            average_temp=weather_location_result.current_temperature,
            rainfall=0.0,  # Temporary placeholder
            humidity=weather_location_result.humidity
        )

        # 7. Create or update weather record
        updated_weather = update_weather_data(
            db=db,
            location=updated_location,
            weather_data=weather_data,
            season_id=season_id
        )

        # 8. Commit everything together
        db.commit()

        db.refresh(farm_record)
        db.refresh(updated_location)
        db.refresh(updated_weather)

        return farm_record, updated_location, updated_weather

    except Exception:
        db.rollback()
        raise