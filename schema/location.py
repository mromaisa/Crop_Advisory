from pydantic import BaseModel, Field, ConfigDict

class locationCreate(BaseModel):
    # id: int = Field(...)
    village_name: str = Field(..., min_length=1)
    district: str = Field(..., min_length=1)
    province: str = Field(..., min_length=1)
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    altitude: float | None = Field(default=None, ge=-500)

class locationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    district: str
    province: str
    latitude: float
    longitude: float
    altitude: float