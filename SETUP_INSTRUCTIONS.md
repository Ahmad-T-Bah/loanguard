# LoanGuard - Setup & GitHub Push Instructions

## Current Status

All files have been created and committed locally. The repository is ready to be pushed to GitHub.

## Files Created

✅ Backend:
- `backend/train.py` - Model training script (Random Forest + SMOTE)
- `backend/main.py` - FastAPI application with /predict and /health endpoints
- `backend/requirements.txt` - Python dependencies

✅ Frontend:
- `frontend/src/app/page.tsx` - Main page with header and form
- `frontend/src/app/layout.tsx` - Root layout
- `frontend/src/app/globals.css` - Global Tailwind styles
- `frontend/src/components/LoanForm.tsx` - Form with 9 input fields
- `frontend/src/components/ResultCard.tsx` - Results display with color coding
- `frontend/package.json` - Next.js 14 dependencies
- `frontend/tsconfig.json` - TypeScript config
- `frontend/tailwind.config.js` - Tailwind CSS config
- `frontend/postcss.config.js` - PostCSS config
- `frontend/next.config.js` - Next.js config

✅ Documentation:
- `README.md` - Comprehensive documentation
- `.gitignore` - Git ignore rules

## Local Git Setup

The repository has been initialized with a master branch and initial commit:
- Commit: `d9ad17c`
- Message: "Initial commit — LoanGuard loan risk assessment app"

## To Push to GitHub

### Option 1: Using GitHub Web UI (Recommended)

1. Go to https://github.com/new
2. Fill in the details:
   - Repository name: `loanguard`
   - Description: `Loan Default Risk Assessment Tool`
   - Set to Public
   - Do NOT initialize with README, .gitignore, or license
3. Click "Create repository"
4. Copy the HTTPS URL from the quick setup
5. Run the following commands:

```bash
cd /sessions/amazing-dreamy-brown/mnt/outputs/loanguard
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/loanguard.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

### Option 2: Using GitHub CLI (if installed)

```bash
cd /sessions/amazing-dreamy-brown/mnt/outputs/loanguard
git branch -M main
gh repo create loanguard --public --source=. --remote=origin --push
```

## Starting the Application Locally

### Backend

```bash
cd /sessions/amazing-dreamy-brown/mnt/outputs/loanguard/backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Train the model
python train.py

# Start API server
python -m uvicorn main:app --reload
```

The backend will be available at: http://localhost:8000

### Frontend

```bash
cd /sessions/amazing-dreamy-brown/mnt/outputs/loanguard/frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will be available at: http://localhost:3000

## Features

✅ Machine Learning:
- Random Forest classifier (100 trees)
- SMOTE for class imbalance handling
- Feature importance extraction
- 9 predictive features

✅ API Features:
- POST /predict endpoint with JSON request/response
- GET /health endpoint
- CORS enabled for localhost:3000
- Risk scoring (0-100)
- Three-tier recommendations (Approve/Review/Deny)
- Top 3 risk factors with importance scores

✅ UI Features:
- Responsive form design
- Real-time prediction
- Color-coded results (green/yellow/red)
- Progress bar visualization
- Confidence percentage display
- Error handling
- Loading states

## Decision Thresholds

- Approve: probability < 0.25 (risk score < 25)
- Review: probability 0.25-0.55 (risk score 25-55)
- Deny: probability > 0.55 (risk score > 55)

## Next Steps

1. Complete the GitHub push using Option 1 or Option 2 above
2. Set up the backend (train.py creates model artifacts)
3. Set up the frontend (npm install & npm run dev)
4. Open http://localhost:3000 and test the application

## Project Directory

Location: `/sessions/amazing-dreamy-brown/mnt/outputs/loanguard/`

Directory structure:
```
loanguard/
├── .git/              (git repository)
├── .gitignore         (version control ignore rules)
├── README.md          (comprehensive documentation)
├── SETUP_INSTRUCTIONS.md (this file)
├── backend/
│   ├── train.py       (model training)
│   ├── main.py        (FastAPI server)
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── app/
    │   │   ├── page.tsx
    │   │   ├── layout.tsx
    │   │   └── globals.css
    │   └── components/
    │       ├── LoanForm.tsx
    │       └── ResultCard.tsx
    ├── package.json
    ├── tsconfig.json
    ├── tailwind.config.js
    ├── postcss.config.js
    └── next.config.js
```

Good luck! 🚀
