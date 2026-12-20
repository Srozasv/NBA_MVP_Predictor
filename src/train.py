# =============================================================================
# MODEL TRAINING & CROSS-VALIDATION PIPELINE (src/train.py)
# =============================================================================
# Purpose:
#   Trains machine learning models to predict MVP Vote Share (Vote%),
#   tunes hyperparameters using Leave-One-Season-Out (LOSO) cross-validation,
#   and exports the trained model artifact to models/.
#
# Key Tasks to Implement:
#   1. Load Engineered Features:
#      - Import engineered features from data/processed/mvp_dataset.csv (or feature_engineering.py).
#      - Separate predictors (X) from the target (y = 'Vote%').
#      - Preserve the 'Season' column for group-based cross-validation.
#
#   2. Leave-One-Season-Out (LOSO) Cross-Validation:
#      - Iterate through seasons: train on 11 seasons, validate on the remaining 1 season.
#      - Avoid random K-Fold or random train/test split to prevent temporal leakage.
#
#   3. Model Selection & Experiments:
#      - Train and compare regression / ranking models:
#        * Ridge / Lasso Regression
#        * Random Forest Regressor
#        * XGBoost / LightGBM Regressor or Ranker
#
#   4. Hyperparameter Tuning:
#      - Use GridSearchCV or RandomizedSearchCV scoped inside season CV loops.
#
#   5. Evaluation & Export:
#      - Compute validation metrics: RMSE, MAE, and Top-1 MVP Ranking Accuracy.
#      - Retrain best model configuration on full training set.
#      - Save model artifact (and scaler) to models/mvp_model.pkl using joblib.
# =============================================================================

# TODO: Import pandas, numpy, scikit-learn (Ridge, RandomForestRegressor, LeaveOneGroupOut), joblib

# TODO: Load dataset and define features X, target y, groups = df['Season']

# TODO: Set up Leave-One-Season-Out (LOSO) cross-validation loop

# TODO: Train models and evaluate top-1 ranking accuracy per season

# TODO: Save final trained model artifact to models/mvp_model.pkl

