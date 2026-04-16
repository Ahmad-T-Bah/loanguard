"""
LoanGuard FastAPI Backend
Serves loan risk predictions via REST API
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import os
from pathlib import Path

app = FastAPI(title="LoanGuard", version="1.0.0")

# Enable CORS for frontend (localhost:3000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and features
MODEL_PATH = Path(__file__).parent / "model.pkl"
FEATURES_PATH = Path(__file__).parent / "features.pkl"

model = None
features = None
feature_importances = None

def load_model():
    global model, features, feature_importances
    try:
        if MODEL_PATH.exists() and FEATURES_PATH.exists():
            model = joblib.load(MODEL_PATH)
            features = joblib.load(FEATURES_PATH)
            feature_importances = model.feature_importances_
            print("Model loaded successfully")
        else:
            print("WARNING: Model files not found. Please run train.py first.")
    except Exception as e:
        print(f"Error loading model: {e}")

@app.on_event("startup")
async def startup_event():
    load_model()

# Request/Response Models
class LoanApplication(BaseModel):
    loan_amnt: float
    int_rate: float
    annual_inc: float
    dti: float
    delinq_2yrs: float
    fico_range_low: float
    open_acc: float
    revol_util: float
    term: float

class PredictionResult(BaseModel):
    risk_score: int
    recommendation: str
    confidence: float
    probability_of_default: float
    top_risk_factors: list

# Feature display names
FEATURE_LABELS = {
    'loan_amnt': 'Loan Amount',
    'int_rate': 'Interest Rate',
    'annual_inc': 'Annual Income',
    'dti': 'Debt-to-Income Ratio',
    'delinq_2yrs': 'Delinquencies (2yr)',
    'fico_range_low': 'FICO Score',
    'open_acc': 'Open Accounts',
    'revol_util': 'Revolving Utilization',
    'term': 'Term (months)'
}

@app.get("/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }

@app.post("/predict", response_model=PredictionResult)
async def predict(application: LoanApplication):
    """
    Predict loan default risk

    Returns:
    - risk_score: 0-100 scale
    - recommendation: Approve, Review, or Deny
    - confidence: Confidence percentage
    - probability_of_default: Raw probability
    - top_risk_factors: Top 3 risk factors with labels
    """
    if model is None:
        return {
            "error": "Model not loaded. Please train the model first.",
            "risk_score": 0,
            "recommendation": "Error",
            "confidence": 0,
            "probability_of_default": 0,
            "top_risk_factors": []
        }

    # Prepare input
    input_data = [[
        application.loan_amnt,
        application.int_rate,
        application.annual_inc,
        application.dti,
        application.delinq_2yrs,
        application.fico_range_low,
        application.open_acc,
        application.revol_util,
        application.term
    ]]

    # Get prediction
    default_prob = model.predict_proba(input_data)[0][1]
    risk_score = int(default_prob * 100)

    # Determine recommendation
    if default_prob < 0.25:
        recommendation = "Approve"
    elif default_prob < 0.55:
        recommendation = "Review"
    else:
        recommendation = "Deny"

    # Get top risk factors
    feature_importance_dict = dict(zip(features, feature_importances))
    sorted_features = sorted(
        feature_importance_dict.items(),
        key=lambda x: x[1],
        reverse=True
    )

    top_risk_factors = [
        {
            "name": FEATURE_LABELS.get(feat, feat),
            "importance": round(importance, 4)
        }
        for feat, importance in sorted_features[:3]
    ]

    confidence = round((1 - abs(default_prob - 0.5) * 2) * 100, 1)

    return PredictionResult(
        risk_score=risk_score,
        recommendation=recommendation,
        confidence=confidence,
        probability_of_default=round(default_prob, 4),
        top_risk_factors=top_risk_factors
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
