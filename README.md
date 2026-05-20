# Exoplanet Detection — MLOps Project

A production-ready machine learning pipeline for detecting exoplanets from NASA Kepler telescope data, with habitability analysis and full monitoring stack.

**Live Demo:** https://exoplanet-detection-mlops.onrender.com/docs

---

## What it does

- Classifies stars as confirmed exoplanet hosts or false positives using physical measurements from the Kepler telescope
- Calculates the **Goldilocks (habitable) zone** for each candidate star
- Scores **habitability** based on planet size, equilibrium temperature, insolation flux, and stellar type
- Exposes a REST API with auto-generated documentation
- Tracks API metrics via Prometheus + Grafana

---

## Results

| Metric | Score |
|--------|-------|
| AUC | 0.979 |
| Accuracy | 93% |
| Precision (confirmed) | 88% |
| Recall (confirmed) | 93% |

Model trained on NASA Kepler Cumulative KOI table (9,564 objects, 6,203 after cleaning). Only raw physical measurements used — no post-processing flags or disposition scores.

---

## Tech Stack

- **ML:** XGBoost, Scikit-learn, Pandas, NumPy
- **API:** FastAPI, Uvicorn, Pydantic
- **Monitoring:** Prometheus, Grafana
- **Infra:** Docker, Docker Compose
- **Deploy:** Render

---

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check |
| `/predict` | POST | Predict + habitability analysis |
| `/metrics` | GET | Prometheus metrics |
| `/docs` | GET | Interactive API docs |

### Sample Request

```json
POST /predict
{
  "koi_period": 9.488,
  "koi_time0bk": 170.538,
  "koi_impact": 0.146,
  "koi_duration": 2.959,
  "koi_depth": 615.8,
  "koi_prad": 2.26,
  "koi_teq": 793.0,
  "koi_insol": 93.59,
  "koi_model_snr": 45.8,
  "koi_steff": 5455.0,
  "koi_slogg": 4.467,
  "koi_srad": 0.927
}
```

### Sample Response

```json
{
  "prediction": "CONFIRMED",
  "confidence": 0.984,
  "habitability_score": 20,
  "habitability_reasons": [
    "Sun-like host star",
    "Star's habitable zone includes Earth-like orbit"
  ],
  "goldilocks_zone_AU": {
    "inner": 0.788,
    "outer": 1.135
  }
}
```

---

## Run Locally

```bash
git clone https://github.com/SaxenaRushil/exoplanet-detection-mlops.git
cd exoplanet-detection-mlops
docker compose up --build
```

API: http://localhost:8000/docs  
Prometheus: http://localhost:9090  
Grafana: http://localhost:3000

---

## Dataset

NASA Kepler Cumulative KOI Table — [Kaggle](https://www.kaggle.com/datasets/nasa/kepler-exoplanet-search-results)

---

## Author

Rushil Saxena — M.Tech Data Science
