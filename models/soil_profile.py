from pydantic import BaseModel, Field, ConfigDict, field_validator
from typing import Literal
from datetime import date

SoilCategory = Literal["Sandy", "Clay", "Silt", "Loam", "Peat", "Chalky"]

class SoilProfileForm(BaseModel):
    soil_type: SoilCategory
    nitrogen: float = Field(..., ge=0.0, description="Nitrogen content in mg/kg (ppm)")
    phosphorus: float = Field(..., ge=0.0, description="Phosphorus content in mg/kg (ppm)")
    potassium: float = Field(..., ge=0.0, description="Potassium content in mg/kg (ppm)")
    organic_matter: float = Field(..., ge=0.0, le=100.0, description="Organic matter percentage")
    ph_level: float = Field(..., ge=0.0, le=14.0, description="Soil pH level")
    sample_date: date

    @field_validator("sample_date")
    @classmethod
    def check_date_not_in_future(cls, value: date) -> date:
        if value > date.today():
            raise ValueError("Sample date cannot be in the future.")
        return value    

class SoilResponseFrontend(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    #For the app frontend after the exact attributes is decided
    id: int
    ph_level: float
    organic_matter: float
    nitrogen: int
    phosphorus: int
    potassium: int

class SoilResponseAI(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    #To be decided
    #For the opensource model of the crop advisory
    ph_level: float
    organic_matter: float
    nitrogen: int
    phosphorus: int
    potassium: int