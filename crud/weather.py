from sqlalchemy.orm import Session
from sqlalchemy import select
from database_connection.session import get_db
from models.model import WeatherRecord, Location
from schema.weather import WeatherRequest
from schema.location import locationCreate
from schema.Farm import FarmCreationFarmService
from models.model import WeatherRecord, Location, Farm, Farmer

def create_farm(
    db: Session,
    farm_data: FarmCreationFarmService,
    farmer: Farmer,
    location: Location
):
    new_farm = Farm(
        farmer=farmer,
        location=location,
        farm_name=farm_data.farm_name,
        area_acres=farm_data.area_acres
    )

    db.add(new_farm)
    db.flush()

    return new_farm

def get_weather_data(db: Session, location_id: int, farmer_id: int):

    query = db.scalars(
        select(WeatherRecord)
        .join(
            Farm,
            Farm.location_id == WeatherRecord.location_id
        )
        .where(
            WeatherRecord.location_id == location_id,
            Farm.farmer_id == farmer_id
        )
    ).all()

    return query


def update_location_data(
    db: Session,
    location_data: locationCreate
):

    existing_location = db.scalar(
        select(Location).where(
            Location.village_name == location_data.village_name,
            Location.district == location_data.district,
            Location.province == location_data.province
        )
    )

    if existing_location:
        existing_location.latitude = location_data.latitude
        existing_location.longitude = location_data.longitude
        existing_location.altitude = location_data.altitude

        db.flush()
        return existing_location

    new_location = Location(
        village_name=location_data.village_name,
        district=location_data.district,
        province=location_data.province,
        latitude=location_data.latitude,
        longitude=location_data.longitude,
        altitude=location_data.altitude
    )

    db.add(new_location)
    db.flush()

    return new_location
    
def update_weather_data(
    db: Session,
    location: Location,
    weather_data: WeatherRequest,
    season_id: int
):

    existing_record = db.scalar(
        select(WeatherRecord).where(
            WeatherRecord.location_id == location.location_id,
            WeatherRecord.record_date == weather_data.record_date
        )
    )

    if existing_record:
        existing_record.avg_temp_c = weather_data.average_temp
        existing_record.humidity_pct = weather_data.humidity
        existing_record.rainfall_mm = weather_data.rainfall
        existing_record.season_id = season_id

        db.flush()
        return existing_record

    new_record = WeatherRecord(
        location=location,
        season_id=season_id,
        record_date=weather_data.record_date,
        avg_temp_c=weather_data.average_temp,
        rainfall_mm=weather_data.rainfall,
        humidity_pct=weather_data.humidity
    )

    db.add(new_record)
    db.flush()

    return new_record