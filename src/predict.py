# =============================================================================
# INFERENCE & PREDICTION PIPELINE (src/predict.py)
# =============================================================================
# Purpose:
#   Loads a trained model artifact from models/, generates predicted Vote%
#   for test/new seasons, ranks player contenders 1..N per season, and evaluates
#   prediction accuracy.
#
# Key Tasks to Implement:
#   1. Load Saved Model Artifact:
#      - Load trained model object from models/mvp_model.pkl using joblib.
#
#   2. Load Test Season Data:
#      - Filter processed dataset for test seasons (e.g., Season >= 2024 or new season).
#      - Ensure features match exact training feature schema.
#
#   3. Predict & Rank Contenders:
#      - Compute predicted Vote% for each candidate.
#      - Group by Season and rank players in descending order of predicted Vote%.
#
#   4. Evaluate Model Performance:
#      - Top-1 Accuracy: Did predicted #1 match actual MVP winner?
#      - Top-3 / Top-5 Alignment: Spearman's rank correlation.
#      - Binary Confusion Matrix: True Positive vs False Positive for MVP winner prediction.
#
#   5. Output Results:
#      - Print or save leaderboard table per test season.
#      - Export confusion matrix / prediction plots to reports/figures/.
# =============================================================================

# TODO: Import pandas, numpy, joblib, matplotlib, seaborn, scikit-learn metrics

# TODO: Load saved model artifact from models/mvp_model.pkl

# TODO: Generate predictions on test season data

# TODO: Rank contenders per season and display top-5 predicted candidates

# TODO: Plot and save Confusion Matrix & Rank Correlation plots to reports/figures/

