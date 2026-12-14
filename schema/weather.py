from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class WeatherRequest(BaseModel):
    location_id: int = Field(...)
    season_id: int = Field(...)
    average_temp: float = Field(...)
    rainfall: float = Field(...)
    humidity: float = Field(...)
    # sunshine_hours: float = Field(...)

class WeatherResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    location_id: int
    average_temp: float
    min_temp: float
    max_temp: float
    rainfall: float
    humidity: float

class WeatherResponseAI(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    average_temp: float
    humidity: float
    rainfall: float

class LocationAPIRequest(BaseModel):
    district: str = Field(...)
    province: str = Field(...)
    countryCode: str = "PK"

class WeatherAPIRequest(BaseModel):
    latitude: float = Field(...)
    longitude: float = Field(...)


class WeatherLocationAPIResponse(BaseModel):

    district_name: str = Field(min_length=1)
    province: str = Field(min_length=1)
    country_code: str

    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    altitude: float | None = None

    current_temperature: float
    humidity: int = Field(ge=0, le=100)
    wind_speed: float = Field(ge=0)

    record_time: datetime
