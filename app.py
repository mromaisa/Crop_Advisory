from fastapi import Depends, FastAPI, Form
from sqlalchemy.orm import Session
from database_connection.session import get_db
from sqlalchemy import text
from models.weather import LocationAPIRequest
from buisness_logic.get_weather_api import get_data_external_api


from typing import Annotated
from models.Farm import FarmProfileForm
from buisness_logic.farm_service import farm_service


api = FastAPI()

@api.get("/")
def main():
    return {"message": "Hellow World meoooowwww!!"}

#Testing first endpoint of the app
@api.get("/test")
def get_farm(db: Session = Depends(get_db)):
    query = db.execute(text("SELECT * FROM Farm")).mappings().all()
    print (type(query))
    return query


location_data = LocationAPIRequest(
    district="wah",
    province="punjab",
    countryCode="PK"
)


# @api.post("/farm_register")
# def get_farm_data(farm_data: Annotated[FarmProfileForm, Form()], db: Session = Depends(get_db)):
#     farmer_id = 1 #For testing rn
#     farm_service(farm_data, farmer_id, db)

