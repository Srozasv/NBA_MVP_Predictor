import re
from pathlib import Path
import pandas as pd

# Automatically locate the data directory regardless of where the script is executed
script_dir = Path(__file__).resolve().parent
project_root = script_dir.parent if script_dir.name == "src" else script_dir

data_dir = project_root / "data"
merged_dir = data_dir / "merged" if (data_dir / "merged").exists() else (data_dir / "merged_seasons")
processed_dir = data_dir / "processed"
processed_dir.mkdir(parents=True, exist_ok=True)

# Columns to remove (case-insensitive matching)
columns_to_remove = [
    "Player-additional", "FG", "3P", "2P", "FT", "AWARDS",
    "DRB", "OWS", "DWS", "WS/48", "OBPM", "DBPM", "GS", "POS", "FGA",
    "FTA", "3PA", "2PA", "FG%"
]
cols_to_drop_set = {c.strip().lower() for c in columns_to_remove}

print(f"Reading merged CSVs from: {merged_dir}")
print(f"Saving unified dataset to: {processed_dir / 'mvp_dataset.csv'}\n")

csv_files = sorted(merged_dir.glob("*.csv"))

if not csv_files:
    print("No CSV files found in merged directory.")

all_seasons_data = []

for file_path in csv_files:
    df = pd.read_csv(file_path)
    initial_count = len(df)
    
    # Extract season year from filename (e.g. merge_2024.csv -> 2024)
    year_match = re.search(r"(\d{4})", file_path.name)
    season_year = int(year_match.group(1)) if year_match else None

    # 1. Remove specified columns
    actual_cols_to_drop = [c for c in df.columns if c.lower() in cols_to_drop_set]
    df = df.drop(columns=actual_cols_to_drop)

    # 2. Filter players: remove players with PTS < 19 or MP < 25 or G < 42 (keep PTS >= 19 and MP >= 25 and G >= 42)
    for col in ["PTS", "MP", "G"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    condition = (df["PTS"] >= 19) & (df["MP"] >= 30) & (df["G"] >= 50)
    df = df[condition].copy()

    # Add Year/Season column for ML training and filtering
    if season_year:
        df["Season"] = season_year

    all_seasons_data.append(df)
    
    vote_count = (df["Votes"] > 0).sum() if "Votes" in df.columns else (df["Vote%"] > 0).sum() if "Vote%" in df.columns else 0
    print(f"✓ Processed {file_path.name}: {initial_count} -> {len(df)} players retained (MVP votes: {vote_count}) | {len(df.columns)} columns")

# Save single unified dataset combining all seasons
if all_seasons_data:
    combined_df = pd.concat(all_seasons_data, ignore_index=True)
    combined_path = processed_dir / "mvp_dataset.csv"
    combined_df.to_csv(combined_path, index=False)
    print(f"\n✓ Saved unified dataset with all seasons to: {combined_path.name} ({len(combined_df)} total rows)")

print("\nData selection completed successfully!")

#  # 2. Filter players: remove players with PTS < 19 or MP < 25 or G < 42 (keep PTS >= 19 and MP >= 25 and G >= 42)
#     for col in ["PTS", "BPM", "PER", "MP", "G"]:
#         if col in df.columns:
#             df[col] = pd.to_numeric(df[col], errors="coerce")

#     condition = (df["PTS"] >= 19) & (df["MP"] >= 30) & (df["G"] >= 50) & (df["BPM"] >= 5.5) & (df["PER"] >= 21)
#     df = df[condition].copy()
