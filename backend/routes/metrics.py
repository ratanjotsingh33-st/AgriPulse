from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import models, schemas, auth_utils
from ..database import get_db

router = APIRouter(prefix="/metrics", tags=["Soil Metrics"])

@router.post("/upload", response_model=schemas.SoilMetricCreate)
def upload_metrics(
    metric: schemas.SoilMetricCreate, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(auth_utils.get_current_user)
):
    """
    Upload manual soil metrics for a specific plot.
    Checks if the plot belongs to the logged-in user before saving.
    """
    # 1. Verify the plot exists and belongs to the current user
    plot = db.query(models.Plot).filter(
        models.Plot.plot_id == metric.plot_id,
        models.Plot.user_id == current_user.user_id
    ).first()
    
    if not plot:
        raise HTTPException(
            status_code=403, 
            detail="Plot not found or you don't have permission to add metrics to this plot."
        )

    # 2. Save the metric data
    new_metric = models.SoilMetric(
        plot_id=metric.plot_id,
        soil_ph=metric.soil_ph,
        nitrogen=metric.nitrogen,
        phosphorus=metric.phosphorus,
        potassium=metric.potassium,
        humidity=metric.humidity,
        rainfall=metric.rainfall
    )
    
    db.add(new_metric)
    db.commit()
    db.refresh(new_metric)
    
    return new_metric