# NBA MVP Machine Learning Predictor (`MVP_ML`)

A supervised machine learning project designed to predict NBA Most Valuable Player (MVP) voting shares and rank top candidates for any NBA season from 2015 to present.

---

## 📁 Project Architecture

```text
MVP_ML/
├── data/
│   ├── raw/                        # Untouched raw CSVs (advanced, per_game, MVP_voting, standings)
│   ├── merged/                     # Output of data_merge.py (Merged datasets per season)
│   └── processed/                  # Output of feature_selection.py (mvp_dataset.csv)
│
├── notebooks/                      # Exploratory Data Analysis & Prototyping
│   ├── 01_exploratory_data_analysis.ipynb
│   └── 02_model_experiments.ipynb
│
├── src/                            # Modular Pipeline Scripts
│   ├── data_merge.py               # Step 1: Ingestion & merging
│   ├── feature_selection.py        # Step 2: Row filtering & feature column selection
│   ├── feature_engineering.py      # Step 3: Season normalization & feature creation
│   ├── train.py                    # Step 4: Model training, hyperparameter tuning & CV
│   └── predict.py                  # Step 5: Inference, ranking & evaluation
│
├── models/                         # Trained model artifacts (.pkl / .joblib)
├── reports/                        # Saved visual charts & confusion matrices
│   └── figures/
│
├── requirements.txt                # Python dependencies
└── README.md                       # Project documentation
```

---

## 🚀 Getting Started

### 1. Environment Setup
Create and activate a Python virtual environment, then install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Running the Data & ML Pipeline

#### Step 1: Merge Raw Datasets
Merges raw `advanced`, `per_game`, `standings`, and `MVP_voting` tables:
```bash
python3 src/data_merge.py
```

#### Step 2: Data & Feature Selection
Applies qualification filters (`PTS >= 19`, `MP >= 25`, `G >= 42`), prunes unneeded columns, and outputs `data/processed/mvp_dataset.csv`:
```bash
python3 src/feature_selection.py
```

#### Step 3: Feature Engineering (Custom)
Normalizes features per season (z-scores, standing ranks):
```bash
python3 src/feature_engineering.py
```

#### Step 4: Train & Tune Models
Trains regression/ranking models using Leave-One-Season-Out (LOSO) cross-validation and saves the best model to `models/`:
```bash
python3 src/train.py
```

#### Step 5: Run Inference & Predictions
Loads `models/mvp_model.pkl`, ranks contenders per season, and generates top-1 prediction reports:
```bash
python3 src/predict.py
```

---

## 📊 Evaluation & Metrics

- **Regression Loss**: Root Mean Squared Error (RMSE) and MAE on `Vote%`.
- **Top-1 Ranking Accuracy**: Percentage of test seasons where the predicted #1 contender matches the actual MVP winner.
- **Confusion Matrix**: Binary evaluation of Top-1 MVP Winner vs Non-Winner predictions.

