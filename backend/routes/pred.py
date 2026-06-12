import os, joblib, requests
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Plot, SoilMetric
from ..auth_utils import get_current_user

router = APIRouter(prefix="/predict", tags=["Predictions"])

# Load ML Models
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
rf_yield = joblib.load(os.path.join(BASE_DIR, 'ml/saved_models/yield_model.pkl'))
xgb_disease = joblib.load(os.path.join(BASE_DIR, 'ml/saved_models/disease_model.pkl'))
rf_crop = joblib.load(os.path.join(BASE_DIR, 'ml/saved_models/crop_model.pkl'))

def get_weather(lat, lon):
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        return {"temp": 28.0, "humidity": 65.0, "rainfall": 120.0} # Fallback
    
    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
    res = requests.get(url).json()
    try:
        return {
            "temp": res['main']['temp'],
            "humidity": res['main']['humidity'],
            "rainfall": res.get('rain', {}).get('1h', 0) * 24 # Rough estimate
        }
    except KeyError:
        return {"temp": 28.0, "humidity": 65.0, "rainfall": 120.0}

def get_season():
    month = datetime.now().month
    if 6 <= month <= 10: return "Kharif (Monsoon)"
    elif 11 <= month or month <= 3: return "Rabi (Winter)"
    else: return "Zaid (Summer)"

@router.get("/dashboard/{plot_id}")
def full_intelligence(plot_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    plot = db.query(Plot).filter(Plot.plot_id == plot_id, Plot.user_id == current_user.user_id).first()
    if not plot: raise HTTPException(404, "Plot not found")
    
    metric = db.query(SoilMetric).filter(SoilMetric.plot_id == plot_id).order_by(SoilMetric.timestamp.desc()).first()
    if not metric: raise HTTPException(400, "No soil metrics found. Please input data.")

    weather = get_weather(plot.latitude, plot.longitude)
    features_6 = [[metric.nitrogen, metric.phosphorus, metric.potassium, metric.soil_ph, weather['rainfall'], weather['humidity']]]
    features_crop = [[metric.nitrogen, metric.phosphorus, metric.potassium, metric.soil_ph, weather['temp'], weather['rainfall']]]

    yield_pred = rf_yield.predict(features_6)[0]
    disease_prob = xgb_disease.predict_proba(features_6)[0][1] * 100
    crop_rec = rf_crop.predict(features_crop)[0]

    return {
        "yield_prediction_tons_per_ha": round(yield_pred, 2),
        "disease_risk_percentage": round(disease_prob, 2),
        "recommended_crop": crop_rec,
        "current_season": get_season(),
        "weather_data": weather,
        "soil_data": {"N": metric.nitrogen, "P": metric.phosphorus, "K": metric.potassium, "pH": metric.soil_ph}
    }