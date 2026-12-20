import re
import sys
from pathlib import Path
import pandas as pd

# -----------------------------------------------------------------------------
# NBA Team Names Mapping
# -----------------------------------------------------------------------------
nba_teams = [
    "Atlanta Hawks - ATL",
    "Boston Celtics - BOS",
    "Brooklyn Nets - BKN",
    "Charlotte Hornets - CHA",
    "Chicago Bulls - CHI",
    "Cleveland Cavaliers - CLE",
    "Dallas Mavericks - DAL",
    "Denver Nuggets - DEN",
    "Detroit Pistons - DET",
    "Golden State Warriors - GSW",
    "Houston Rockets - HOU",
    "Indiana Pacers - IND",
    "Los Angeles Clippers - LAC",
    "Los Angeles Lakers - LAL",
    "Memphis Grizzlies - MEM",
    "Miami Heat - MIA",
    "Milwaukee Bucks - MIL",
    "Minnesota Timberwolves - MIN",
    "New Orleans Pelicans - NOP",
    "New York Knicks - NYK",
    "Oklahoma City Thunder - OKC",
    "Orlando Magic - ORL",
    "Philadelphia 76ers - PHI",
    "Phoenix Suns - PHX",
    "Portland Trail Blazers - POR",
    "Sacramento Kings - SAC",
    "San Antonio Spurs - SAS",
    "Toronto Raptors - TOR",
    "Utah Jazz - UTA",
    "Washington Wizards - WAS",
]

team_map = {}
for entry in nba_teams:
    full_name, code = entry.split(" - ")
    team_map[full_name.strip()] = code.strip()

# Alias map for standardizing common historical/alternative abbreviations
team_alias_map = {
    "BRK": "BKN",
    "PHO": "PHX",
    "CHO": "CHA",
    "CHH": "CHA",
    "NOH": "NOP",
    "NOK": "NOP",
}


def map_team_name(val):
    """Maps full team names or variations (e.g., with playoff asterisks) to 3-letter codes."""
    if not isinstance(val, str):
        return val
    cleaned = val.replace("*", "").strip()
    if cleaned in team_map:
        return team_map[cleaned]
    for full, code in team_map.items():
        if full.lower() in cleaned.lower():
            return code
    return cleaned


def filter_multi_team_players(df):
    """
    For players that played for more than one team in a season,
    keeps only the combined row (Team ending in 'TM', such as '2TM', '3TM', etc.)
    and deletes their individual team stints.
    """
    if df.empty or "Player" not in df.columns:
        return df

    player_counts = df["Player"].value_counts()
    multi_players = player_counts[player_counts > 1].index

    if "Team" in df.columns:
        is_multi = df["Player"].isin(multi_players)
        is_tm_row = df["Team"].astype(str).str.endswith("TM")
        df_filtered = df[~is_multi | is_tm_row].copy()
        return df_filtered.drop_duplicates(subset=["Player"], keep="first")

    return df.drop_duplicates(subset=["Player"], keep="first")


# -----------------------------------------------------------------------------
# Step 1: Locate and Validate Required Folders & File Counts
# -----------------------------------------------------------------------------
script_dir = Path(__file__).resolve().parent
project_root = script_dir.parent if script_dir.name == "src" else script_dir

data_dir = project_root / "data"
raw_dir = data_dir / "raw" if (data_dir / "raw").exists() else data_dir

required_folders = ["advanced", "per_game", "MVP_voting", "standings"]
folder_paths = {folder: raw_dir / folder for folder in required_folders}

# Check existence of required folders
missing_folders = [f for f, p in folder_paths.items() if not p.exists() or not p.is_dir()]
if missing_folders:
    print(f"Error: The following required folders are missing in {raw_dir}: {', '.join(missing_folders)}")
    sys.exit(1)

# Count CSV files in each required folder
file_counts = {folder: len(list(p.glob("*.csv"))) for folder, p in folder_paths.items()}
unique_counts = set(file_counts.values())

if len(unique_counts) > 1:
    print("Error: Folders do not contain the same amount of CSV files:")
    for folder, count in file_counts.items():
        print(f"  - {folder}: {count} CSV files")
    sys.exit(1)

print(f"All required folders verified! Each contains {list(unique_counts)[0]} CSV files.")

# Check or create merged output directory
output_dir = data_dir / "merged"
if not output_dir.exists():
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"Created folder: {output_dir}")
else:
    print(f"Output folder ready: {output_dir}")


# -----------------------------------------------------------------------------
# Step 2: Read, Clean, and Merge Data for Every Available Year
# -----------------------------------------------------------------------------
# Identify all available years from the files in 'advanced'
years = sorted([
    int(m.group(1))
    for f in folder_paths["advanced"].glob("*.csv")
    if (m := re.search(r"(\d{4})", f.name))
])

print(f"\nProcessing years: {years}\n")

for year in years:
    advanced_file = folder_paths["advanced"] / f"advanced_{year}.csv"
    per_game_file = folder_paths["per_game"] / f"per_game_{year}.csv"
    mvp_file = folder_paths["MVP_voting"] / f"MVP_voting_{year}.csv"
    standings_file = folder_paths["standings"] / f"standings_{year}.csv"

    # Fallback search if casing differs
    if not mvp_file.exists():
        mvp_candidates = list(folder_paths["MVP_voting"].glob(f"*{year}*.csv"))
        mvp_file = mvp_candidates[0] if mvp_candidates else mvp_file

    if not standings_file.exists():
        standings_candidates = list(folder_paths["standings"].glob(f"*{year}*.csv"))
        standings_file = standings_candidates[0] if standings_candidates else standings_file

    # Load CSV files
    try:
        advanced_df = pd.read_csv(advanced_file)
    except Exception:
        advanced_df = pd.DataFrame()

    try:
        per_game_df = pd.read_csv(per_game_file)
    except Exception:
        per_game_df = pd.DataFrame()

    try:
        mvp_df = pd.read_csv(mvp_file)
    except Exception:
        mvp_df = pd.DataFrame()

    try:
        standings_df = pd.read_csv(standings_file)
    except Exception:
        standings_df = pd.DataFrame()

    # 1. Clean multi-team players in advanced and per_game
    advanced_clean = filter_multi_team_players(advanced_df)
    per_game_clean = filter_multi_team_players(per_game_df)

    # Standardize team abbreviation aliases if present
    if "Team" in advanced_clean.columns:
        advanced_clean["Team"] = advanced_clean["Team"].replace(team_alias_map)
    if "Team" in per_game_clean.columns:
        per_game_clean["Team"] = per_game_clean["Team"].replace(team_alias_map)

    # 2. Merge advanced and per_game on Player, removing duplicated columns
    if not advanced_clean.empty and not per_game_clean.empty:
        overlap = set(advanced_clean.columns).intersection(set(per_game_clean.columns))
        cols_to_drop = list(overlap - {"Player"})
        per_game_unique = per_game_clean.drop(columns=cols_to_drop)
        merged_df = pd.merge(advanced_clean, per_game_unique, on="Player", how="outer")
    elif not advanced_clean.empty:
        merged_df = advanced_clean.copy()
    elif not per_game_clean.empty:
        merged_df = per_game_clean.copy()
    else:
        merged_df = pd.DataFrame()

    # 3. Process MVP_voting (keep only Player and First, renamed to Votes with raw count values)
    if not mvp_df.empty:
        p_col = next((c for c in mvp_df.columns if c.strip().lower() == "player"), None)
        f_col = next(
            (c for c in mvp_df.columns if c.strip().lower() in ["first", "votes", "vote%", "vote share"]),
            None,
        )

        if p_col and f_col:
            mvp_clean = mvp_df[[p_col, f_col]].copy()
            mvp_clean.rename(columns={p_col: "Player", f_col: "Votes"}, inplace=True)
            mvp_clean["Votes"] = pd.to_numeric(mvp_clean["Votes"], errors="coerce").fillna(0)

            if not merged_df.empty and "Player" in merged_df.columns:
                merged_df = pd.merge(merged_df, mvp_clean, on="Player", how="left")
                merged_df["Votes"] = merged_df["Votes"].fillna(0)

    # 4. Process Standings (keep only Team and Overall renamed to W, keep first two numbers)
    if not standings_df.empty:
        team_col = None
        overall_col = None

        for c in standings_df.columns:
            c_lower = c.strip().lower()
            if c_lower in ["team", "tm"] or "team" in c_lower or "conference" in c_lower:
                if team_col is None:
                    team_col = c
            elif c_lower in ["overall", "overal", "w-l", "w/l", "w"] or "overal" in c_lower:
                if overall_col is None:
                    overall_col = c

        if team_col is None and len(standings_df.columns) > 0:
            team_col = standings_df.columns[0]
        if overall_col is None and len(standings_df.columns) > 1:
            overall_col = standings_df.columns[1]

        cols_to_keep = [c for c in [team_col, overall_col] if c is not None]
        standings_clean = standings_df[cols_to_keep].copy()

        rename_dict = {}
        if team_col:
            rename_dict[team_col] = "Team"
        if overall_col:
            rename_dict[overall_col] = "W"
        standings_clean.rename(columns=rename_dict, inplace=True)

        if "Team" in standings_clean.columns:
            standings_clean["Team"] = standings_clean["Team"].apply(map_team_name)
            standings_clean["Team"] = standings_clean["Team"].replace(team_alias_map)

        if "W" in standings_clean.columns:
            # Keep only the first two numbers (digits)
            standings_clean["W"] = standings_clean["W"].astype(str).str.extract(r"(\d{1,2})")[0]

        if not merged_df.empty and "Team" in merged_df.columns and "Team" in standings_clean.columns:
            merged_df = pd.merge(merged_df, standings_clean, on="Team", how="left")

    # 5. Final adjustments and save
    if not merged_df.empty:
        if "Rk" in merged_df.columns:
            merged_df.drop(columns=["Rk"], inplace=True)

        # Remove any duplicate column names if any exist
        merged_df = merged_df.loc[:, ~merged_df.columns.duplicated()]

        output_path = output_dir / f"merge_{year}.csv"
        merged_df.to_csv(output_path, index=False)
        print(f"✓ Successfully merged {year}: {len(merged_df)} players -> saved to {output_path.name}")

print("\nAll seasons merged successfully!")