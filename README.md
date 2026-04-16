# LoanGuard

LoanGuard is an intelligent loan default risk assessment tool that predicts whether a loan applicant is likely to default. It leverages machine learning to provide risk scores, approval recommendations, and interpretable risk factors to assist in credit decisioning.

## What It Does

LoanGuard takes applicant data as input and returns:
- **Risk Score** (0-100): A normalized risk score where higher values indicate greater default risk
- **Recommendation**: One of three decisions:
  - **Approve**: Low risk (probability of default < 25%)
  - **Review**: Medium risk (probability of default 25-55%)
  - **Deny**: High risk (probability of default > 55%)
- **Confidence**: How confident the model is in its prediction
- **Probability of Default**: The raw probability of default (0-1)
- **Top Risk Factors**: The three most important features contributing to the risk score, with human-readable labels

## Tech Stack

### Backend
- **Python**: Core language
- **FastAPI**: High-performance REST API framework
- **scikit-learn**: Machine learning library with Random Forest classifier
- **imbalanced-learn**: SMOTE for handling class imbalance
- **joblib**: Model serialization
- **pandas**: Data manipulation
- **matplotlib**: Visualization

### Frontend
- **Next.js 14**: React framework with App Router
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first styling
- **React Hooks**: State management

## Project Structure

```
loanguard/
├── backend/
│   ├── train.py          # Model training script
│   ├── main.py           # FastAPI application
│   ├── requirements.txt   # Python dependencies
│   └── model.pkl         # Trained model (generated after training)
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── page.tsx       # Main page
│   │   │   ├── layout.tsx      # Root layout
│   │   │   └── globals.css     # Global styles
│   │   └── components/
│   │       ├── LoanForm.tsx    # Form component
│   │       └── ResultCard.tsx  # Results component
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   └── next.config.js
└── README.md
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd loanguard/backend
```

2. Create a Python virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Train the model:
```bash
python train.py
```

This will:
- Download/generate loan data
- Train a Random Forest classifier with SMOTE
- Save `model.pkl` and `features.pkl`
- Generate `confusion_matrix.png` and `feature_importance.png`
- Print classification metrics and AUC-ROC score

5. Start the API server:
```bash
python -m uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd loanguard/frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## How the Model Works

### Training Process

1. **Data Loading**: The model is trained on LendingClub loan data (or synthetic data if unavailable)
2. **Feature Selection**: Uses 9 key features:
   - `loan_amnt`: Loan amount in dollars
   - `int_rate`: Interest rate (%)
   - `annual_inc`: Annual income ($)
   - `dti`: Debt-to-income ratio (%)
   - `delinq_2yrs`: Number of delinquencies in past 2 years
   - `fico_range_low`: FICO credit score (lower bound)
   - `open_acc`: Number of open accounts
   - `revol_util`: Revolving utilization (%)
   - `term`: Loan term (months)

3. **Target Variable**: Binary classification
   - 1 = Default/Charged Off
   - 0 = Fully Paid

4. **Class Imbalance Handling**: SMOTE (Synthetic Minority Over-sampling Technique)
   - Oversamples the minority class (defaults) to balance the dataset
   - Reduces bias toward the majority class

5. **Model**: Random Forest Classifier
   - 100 trees
   - Max depth: 15
   - Optimized for probability calibration

### Prediction

When making a prediction, the model:
1. Takes normalized input features
2. Outputs a probability of default (0-1)
3. Converts to 0-100 risk score
4. Applies decision thresholds to recommend action
5. Extracts feature importances for interpretability

## Decision Thresholds

| Probability | Risk Score | Recommendation | Action       |
|-------------|-----------|-----------------|--------------|
| < 0.25     | < 25      | **Approve**     | Accept loan  |
| 0.25–0.55  | 25–55     | **Review**      | Manual review|
| > 0.55     | > 55      | **Deny**        | Reject loan  |

## API Endpoints

### POST /predict
Predicts loan default risk

**Request:**
```json
{
  "loan_amnt": 15000,
  "int_rate": 12,
  "annual_inc": 80000,
  "dti": 25,
  "delinq_2yrs": 0,
  "fico_range_low": 720,
  "open_acc": 8,
  "revol_util": 45,
  "term": 60
}
```

**Response:**
```json
{
  "risk_score": 32,
  "recommendation": "Review",
  "confidence": 87.5,
  "probability_of_default": 0.3256,
  "top_risk_factors": [
    {"name": "Interest Rate", "importance": 0.2145},
    {"name": "Debt-to-Income Ratio", "importance": 0.1876},
    {"name": "Delinquencies (2yr)", "importance": 0.1654}
  ]
}
```

### GET /health
Health check endpoint

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

## Running Locally

**Terminal 1: Start Backend**
```bash
cd backend
source venv/bin/activate
python -m uvicorn main:app --reload
```

**Terminal 2: Start Frontend**
```bash
cd frontend
npm run dev
```

Then open `http://localhost:3000` in your browser.

## Model Evaluation

After training, check these files for model performance:
- `confusion_matrix.png`: Visual confusion matrix on test set
- `feature_importance.png`: Bar chart of feature importances
- Console output: Classification report and ROC-AUC score

## Features

- Clean, intuitive UI for entering loan applicant information
- Real-time predictions with loading states
- Color-coded recommendations (green/yellow/red)
- Risk score progress bar
- Top 3 risk factors with importance percentages
- Error handling for API connectivity issues
- Responsive design (mobile-friendly)
- CORS-enabled API for cross-origin requests

## Performance Considerations

- Model predictions are near-instant (< 100ms)
- Frontend uses controlled form components for smooth UX
- API includes CORS middleware for development
- Efficient feature selection (9 features only)

## Limitations

- Model trained on LendingClub historical data; performance may vary on other loan types
- Synthetic data fallback if real data unavailable; results are for demonstration
- Features should be normalized in production
- Regular retraining recommended as market conditions change

## Future Enhancements

- Database integration for prediction history
- User authentication and authorization
- Batch prediction API
- Model versioning and A/B testing
- Advanced feature engineering
- Custom thresholds per loan product
- Explainability dashboard with SHAP values

## License

MIT License - feel free to use for educational and commercial purposes.

## Support

For issues or questions, please open an issue in the GitHub repository.
