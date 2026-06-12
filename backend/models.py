from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from .database import Base

class User(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    role = Column(String, default="farmer")

class Plot(Base):
    __tablename__ = "plots"
    plot_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    name = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    area = Column(Float)

class SoilMetric(Base):
    __tablename__ = "soil_metrics"
    metric_id = Column(Integer, primary_key=True, index=True)
    plot_id = Column(Integer, ForeignKey("plots.plot_id"))
    timestamp = Column(DateTime, default=func.now())
    soil_ph = Column(Float)
    nitrogen = Column(Float)
    phosphorus = Column(Float)
    potassium = Column(Float)
    humidity = Column(Float)
    rainfall = Column(Float)