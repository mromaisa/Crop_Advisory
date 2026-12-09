from pydantic import BaseModel, Field, EmailStr, ConfigDict
from enum import Enum
from datetime import date

class role(Enum):
    admin = "admin"
    local = "user"

#Creating a farmer requires the validation
class FarmerCreate(BaseModel):
    id: int = Field(...)
    full_name: str = Field(...)
    phone_number: str = Field(..., gt=0, lt=13)
    cnic: int = Field(...)
    email: EmailStr = Field(...)
    role: role = role.local
    password_hash: str = Field(..., gt=8)
    registration_date : date = date.today()

#Creating a login pydantic model
class FarmerLogin(BaseModel):
    cnic: str = Field(...)
    password_hash: str = Field(..., gt=8)

#Creating a Farmer Response Model
class FarmerResponse(BaseModel):
    modelconfig = ConfigDict(from_attributes=True)

    full_name: str
    cnic: str
    email: str
    registration_date: date

