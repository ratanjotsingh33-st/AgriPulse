from pydantic import BaseModel, EmailStr
from typing import Optional, List

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class PlotCreate(BaseModel):
    name: str
    latitude: float
    longitude: float
    area: float

class SoilMetricCreate(BaseModel):
    plot_id: int
    soil_ph: float
    nitrogen: float
    phosphorus: float
    potassium: float
    humidity: Optional[float] = None
    rainfall: Optional[float] = None