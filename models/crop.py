from pydantic import BaseModel, Field, ConfigDict

class CropCreate(BaseModel):
    id : int = Field(...)
    crop_name: str = Field(...)
    crop_category: str = Field(...)
    min_temp: float = Field(...)
    max_temp: float = Field(...)
    min_ph: float = Field(...)
    max_ph: float = Field(...)
    min_rainfall: float = Field(...)
    max_rainfall: float = Field(...)

class CropResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    crop_name: str
    crop_category: str
    min_temp: float
    max_temp: float
    min_ph: float
    max_ph: float
    min_rainfall: float
    max_rainfall: float