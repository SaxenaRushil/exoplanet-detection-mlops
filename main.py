from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
from goldilocks import habitability_score
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI()
Instrumentator().instrument(app).expose(app)

model = joblib.load("exoplanet_model.pkl")
scaler = joblib.load("exoplanet_scaler.pkl")
features = joblib.load("features.pkl")

class StarInput(BaseModel):
    koi_period: float
    koi_time0bk: float
    koi_impact: float
    koi_duration: float
    koi_depth: float
    koi_prad: float
    koi_teq: float
    koi_insol: float
    koi_model_snr: float
    koi_steff: float
    koi_slogg: float
    koi_srad: float

@app.get("/")
def root():
    return {"message": "Exoplanet Detection API"}

@app.post("/predict")
def predict(data: StarInput):
    values = np.array([[
        data.koi_period, data.koi_time0bk, data.koi_impact,
        data.koi_duration, data.koi_depth, data.koi_prad,
        data.koi_teq, data.koi_insol, data.koi_model_snr,
        data.koi_steff, data.koi_slogg, data.koi_srad
    ]])

    scaled = scaler.transform(values)
    prediction = model.predict(scaled)[0]
    probability = model.predict_proba(scaled)[0][1]

    hab_score, reasons, hz_inner, hz_outer = habitability_score(
        data.koi_prad, data.koi_teq, data.koi_insol,
        data.koi_steff, data.koi_srad
    )

    return {
        "prediction": "CONFIRMED" if prediction == 1 else "FALSE POSITIVE",
        "confidence": round(float(probability), 3),
        "habitability_score": hab_score,
        "habitability_reasons": reasons,
        "goldilocks_zone_AU": {
            "inner": hz_inner,
            "outer": hz_outer
        }
    }
