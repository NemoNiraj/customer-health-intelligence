import pandas as pd
import sqlite3
import json
from pathlib import Path

# -----------------------------
# File Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
DB_PATH = BASE_DIR / "customer_health.db"

# -----------------------------
# Load CSV Files
# -----------------------------
accounts_df = pd.read_csv(DATA_DIR / "accounts.csv")

usage_df = pd.read_csv(DATA_DIR / "usage_metrics.csv")

tickets_df = pd.read_csv(DATA_DIR / "support_tickets.csv")

nps_df = pd.read_csv(DATA_DIR / "nps_csat_scores.csv")

# -----------------------------
# Load JSON File
# -----------------------------
with open(DATA_DIR / "meeting_notes.json", "r") as f:
    meeting_notes = json.load(f)

meeting_notes_df = pd.DataFrame(meeting_notes)

# Convert lists/dicts to JSON strings
for col in meeting_notes_df.columns:
    meeting_notes_df[col] = meeting_notes_df[col].apply(
        lambda x: json.dumps(x) if isinstance(x, (dict, list)) else x
    )
# -----------------------------
# Basic Validations
# -----------------------------

print("Running validations...")

# Check duplicate usage rows
duplicates = usage_df.duplicated(
    subset=["account_id", "month"]
).sum()

print(f"Duplicate usage rows: {duplicates}")

# Validate NPS range
invalid_nps = nps_df[
    (nps_df["nps_score"] < 0) |
    (nps_df["nps_score"] > 10)
]

print(f"Invalid NPS rows: {len(invalid_nps)}")

# -----------------------------
# Create SQLite Database
# -----------------------------
conn = sqlite3.connect(DB_PATH)

print("Loading accounts table...")
accounts_df.to_sql(
    "accounts",
    conn,
    if_exists="replace",
    index=False
)

print("Loading usage_metrics table...")
usage_df.to_sql(
    "usage_metrics",
    conn,
    if_exists="replace",
    index=False
)

print("Loading support_tickets table...")
tickets_df.to_sql(
    "support_tickets",
    conn,
    if_exists="replace",
    index=False
)

print("Loading nps_scores table...")
nps_df.to_sql(
    "nps_scores",
    conn,
    if_exists="replace",
    index=False
)

print("Loading meeting_notes table...")
meeting_notes_df.to_sql(
    "meeting_notes",
    conn,
    if_exists="replace",
    index=False
)

print("Database created successfully!")

conn.close()