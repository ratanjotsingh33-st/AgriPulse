import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from xgboost import XGBClassifier
import joblib
import os

os.makedirs('ml/saved_models', exist_ok=True)

# 1. Yield Prediction (Random Forest Regressor)
# Inputs: N, P, K, pH, rainfall, humidity -> Output: Yield (tons/ha)
X_yield = np.random.rand(1000, 6) * 100
y_yield = np.random.rand(1000) * 10
rf_yield = RandomForestRegressor(n_estimators=100)
rf_yield.fit(X_yield, y_yield)
joblib.dump(rf_yield, 'ml/saved_models/yield_model.pkl')

# 2. Disease Risk (XGBoost Classifier)
# Inputs: N, P, K, pH, rainfall, humidity -> Output: 0 (No Disease), 1 (Disease)
X_disease = np.random.rand(1000, 6) * 100
y_disease = np.random.randint(0, 2, 1000)
xgb_disease = XGBClassifier()
xgb_disease.fit(X_disease, y_disease)
joblib.dump(xgb_disease, 'ml/saved_models/disease_model.pkl')

# 3. Crop Recommendation (Random Forest Classifier)
# Inputs: N, P, K, pH, temp, rainfall -> Output: Crop ID
X_crop = np.random.rand(1000, 6) * 100
y_crop = np.random.choice(['Wheat', 'Rice', 'Maize', 'Cotton', 'Sugarcane'], 1000)
rf_crop = RandomForestClassifier(n_estimators=100)
rf_crop.fit(X_crop, y_crop)
joblib.dump(rf_crop, 'ml/saved_models/crop_model.pkl')

print("Models trained and saved in ml/saved_models/")