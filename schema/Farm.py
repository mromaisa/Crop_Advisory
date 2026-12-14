from pydantic import BaseModel, Field, ConfigDict, field_validator
from datetime import date

#Creating the model to validate the creation of the farm database record
class FarmProfileForm(BaseModel):
    farm_name: str = Field(..., min_length=1)
    area: float = Field(..., gt=0, description="Write the area acres in km2")
    village_name: str | None = None
    district: str = Field(..., min_length=1)
    province: str = Field(..., min_length=1)
    sample_date: date

    @field_validator("sample_date")
    @classmethod
    def check_date_not_in_future(cls, value: date) -> date:
        if value > date.today():
            raise ValueError("Sample date cannot be in the future.")
        return value  

class FarmCreationFarmService(BaseModel):
    farm_name: str = Field(..., min_length=1)
    area_acres: float = Field(..., gt=0, description="Write the area acres in acres")

# Farm Response
class FarmResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    farm_name : str
    farmer_id: int
    location_id: int
    area_acres: float
    soil_id: int