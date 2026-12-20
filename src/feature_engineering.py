# =============================================================================
# FEATURE ENGINEERING PIPELINE (src/feature_engineering.py)
# =============================================================================
# Purpose:
#   Transforms the clean dataset (from data/processed/mvp_dataset.csv) into
#   relative, domain-informed features for modern NBA MVP prediction.
#
# Key Tasks to Implement:
#   1. Season Normalization (Z-Scores & Ranks):
#      - Group data by 'Season'.
#      - Compute z-scores (mean=0, std=1) for stats like PTS, MP, PER, BPM, WS, VORP, W.
#      - Calculate in-season percentile ranks for key metrics.
#
#   2. Team Context & Win Percentage:
#      - Convert raw Team Wins ('W') into Team Win Percentage (W / 82 or W / Games Played).
#      - Calculate Team Standing Rank (1st seed, 2nd seed, etc.) per season.
#
#   3. Interaction Ratios & Efficiency Metrics:
#      - Calculate composite indicators (e.g., TS% * USG%, PTS / Team Wins).
#      - Create domain features (e.g., Lead Player Share of team stats).
#
# Outputs:
#   - Returns a feature-engineered DataFrame ready for training/inference,
#     or saves it to data/processed/mvp_features.csv.
# =============================================================================

# TODO: Import pandas, numpy, scikit-learn preprocessors (e.g. StandardScaler)

# TODO: Define functions for season-relative normalization
# def normalize_season_features(df):
#     ...

# TODO: Define functions for team win percentage and rank calculations
# def compute_team_metrics(df):
#     ...

# TODO: Main execution block to load data/processed/mvp_dataset.csv,
#       apply transformations, and return engineered dataset.

