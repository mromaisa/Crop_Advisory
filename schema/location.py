from pydantic import BaseModel, Field, ConfigDict

class locationCreate(BaseModel):
    id: int = Field(...)
    district: str = Field(...)
    province: str
    latitude: float = Field(...)
    longitude: float = Field(...)
    altitude: float = Field(...)

class locationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    district: str
    province: str
    latitude: float
    longitude: float
    altitude: float