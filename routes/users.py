from fastapi import APIRouter, requests, Form, Depends
from models.soil_profile import SoilProfileForm
from models.Farm import FarmProfileForm
from buisness_logic.farm_service import farm_service
from database_connection.session import get_db
from sqlalchemy.orm import Session
from typing import Annotated

router = APIRouter(
    prefix="user",
    tags=["User"]
)

#======================================================
# FARM API's
#======================================================
@router.get("/farm_register")
def get_farm_template():
    pass

@router.post("/farm_register")
def get_farm_data(farm_data: Annotated[FarmProfileForm, Form()], db: Session = Depends(get_db)):
    farmer_id = 1 #For testing rn
    farm_service(farm_data, farmer_id, db)

#======================================================
# SOIL PROFILE API's
#======================================================
@router.get("/soil_create/")
def get_soil_template():
    pass

def get_soil_data(profile: Annotated[SoilProfileForm, Form()]):
    pass
