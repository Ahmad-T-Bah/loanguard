"""
LoanGuard Model Training Script
Trains a Random Forest classifier on LendingClub data to predict loan default risk
"""

import pandas as pd
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE
import matplotlib.pyplot as plt
import warnings

warnings.filterwarnings('ignore')

# Feature names
FEATURES = [
    'loan_amnt',
    'int_rate',
    'annual_inc',
    'dti',
    'delinq_2yrs',
    'fico_range_low',
    'open_acc',
    'revol_util',
    'term'
]

def load_and_prepare_data():
    """Load and prepare LendingClub data for model training"""
    try:
        # Try to load from URL
        url = "https://raw.githubusercontent.com/datasets/lending-club/master/data/accepted_2007_to_2018Q4.csv.zip"
        print("Loading LendingClub dataset...")
        df = pd.read_csv(url, compression='zip', nrows=100000)
    except Exception as e:
        print(f"Could not load from URL ({e}), generating synthetic data instead...")
        # Generate synthetic loan data for demo purposes
        np.random.seed(42)
        n_samples = 10000

        df = pd.DataFrame({
            'loan_amnt': np.random.uniform(1000, 40000, n_samples),
            'int_rate': np.random.uniform(5, 30, n_samples),
            'annual_inc': np.random.uniform(20000, 250000, n_samples),
            'dti': np.random.uniform(0, 50, n_samples),
            'delinq_2yrs': np.random.poisson(0.5, n_samples),
            'fico_range_low': np.random.uniform(620, 850, n_samples),
            'open_acc': np.random.poisson(10, n_samples),
            'revol_util': np.random.uniform(0, 100, n_samples),
            'term': np.random.choice([36, 60], n_samples),
            'loan_status': np.random.choice(
                ['Fully Paid', 'Fully Paid', 'Fully Paid', 'Fully Paid',
                 'Fully Paid', 'Default', 'Charged Off'],
                n_samples,
                p=[0.60, 0.15, 0.15, 0.04, 0.03, 0.02, 0.01]
            )
        })

    # Select relevant columns
    required_cols = FEATURES + ['loan_status']
    available_cols = [col for col in required_cols if col in df.columns]
    df = df[available_cols].copy()

    # Handle missing features by creating them if needed
    for feat in FEATURES:
        if feat not in df.columns:
            if feat == 'term':
                df['term'] = np.random.choice([36, 60], len(df))
            else:
                df[feat] = np.random.normal(df.iloc[:, 0].mean(), df.iloc[:, 0].std(), len(df))

    # Create binary target: 1 if Default or Charged Off, 0 otherwise
    if 'loan_status' in df.columns:
        df['default'] = df['loan_status'].fillna('').str.contains(
            'Default|Charged Off', case=False, na=False
        ).astype(int)
    else:
        # Generate target if loan_status doesn't exist
        df['default'] = np.random.binomial(1, 0.15, len(df))

    # Clean data
    df = df.dropna()
    df = df[(df[FEATURES] > 0).all(axis=1)]  # Remove rows with non-positive values

    print(f"Dataset shape: {df.shape}")
    print(f"Default rate: {df['default'].mean():.2%}")

    return df[FEATURES], df['default']

def train_model(X, y):
    """Train Random Forest with SMOTE for class imbalance"""
    print("\nSplitting data...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("Applying SMOTE for class imbalance...")
    smote = SMOTE(random_state=42, k_neighbors=5)
    X_train_smote, y_train_smote = smote.fit_resample(X_train, y_train)

    print("Training Random Forest...")
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=15,
        min_samples_split=20,
        min_samples_leaf=10,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train_smote, y_train_smote)

    print("\nEvaluating model...")
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)[:, 1]

    # Print metrics
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['No Default', 'Default']))

    auc_score = roc_auc_score(y_test, y_pred_proba)
    print(f"\nROC-AUC Score: {auc_score:.4f}")

    # Save confusion matrix
    print("\nSaving confusion matrix...")
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(8, 6))
    plt.imshow(cm, interpolation='nearest', cmap=plt.cm.Blues)
    plt.title('Confusion Matrix')
    plt.colorbar()
    plt.xlabel('Predicted Label')
    plt.ylabel('True Label')
    plt.xticks([0, 1], ['No Default', 'Default'])
    plt.yticks([0, 1], ['No Default', 'Default'])
    for i in range(2):
        for j in range(2):
            plt.text(j, i, str(cm[i, j]), ha='center', va='center', color='white')
    plt.savefig('confusion_matrix.png', dpi=100, bbox_inches='tight')
    plt.close()
    print("Saved: confusion_matrix.png")

    # Save feature importance
    print("Saving feature importance...")
    feature_importance = pd.DataFrame({
        'feature': FEATURES,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)

    plt.figure(figsize=(10, 6))
    plt.barh(feature_importance['feature'], feature_importance['importance'])
    plt.xlabel('Importance')
    plt.title('Feature Importance')
    plt.gca().invert_yaxis()
    plt.savefig('feature_importance.png', dpi=100, bbox_inches='tight')
    plt.close()
    print("Saved: feature_importance.png")

    return model, FEATURES

def main():
    print("=" * 50)
    print("LoanGuard Model Training")
    print("=" * 50)

    # Load and prepare data
    X, y = load_and_prepare_data()

    # Train model
    model, features = train_model(X, y)

    # Save model and features
    print("\nSaving model artifacts...")
    joblib.dump(model, 'model.pkl')
    joblib.dump(features, 'features.pkl')
    print("Saved: model.pkl")
    print("Saved: features.pkl")

    print("\n" + "=" * 50)
    print("Training complete!")
    print("=" * 50)

if __name__ == '__main__':
    main()
