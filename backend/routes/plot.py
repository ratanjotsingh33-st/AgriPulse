from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import models, schemas, auth_utils
from ..database import get_db

router = APIRouter(prefix="/plots", tags=["Plot Management"])

@router.post("/", response_model=schemas.PlotCreate)
def create_plot(
    plot: schemas.PlotCreate, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(auth_utils.get_current_user)
):
    """
    Create a new plot associated with the currently logged-in user.
    """
    new_plot = models.Plot(
        user_id=current_user.user_id,
        name=plot.name,
        latitude=plot.latitude,
        longitude=plot.longitude,
        area=plot.area
    )
    db.add(new_plot)
    db.commit()
    db.refresh(new_plot)
    return new_plot

@router.get("/", response_model=list[schemas.PlotCreate])
def get_user_plots(
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(auth_utils.get_current_user)
):
    """
    Retrieve all plots belonging to the currently logged-in user.
    """
    plots = db.query(models.Plot).filter(models.Plot.user_id == current_user.user_id).all()
    return plots