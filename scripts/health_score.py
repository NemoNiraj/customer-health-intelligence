import sqlite3
import pandas as pd
from pathlib import Path

# -----------------------------------
# Paths
# -----------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "customer_health.db"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# -----------------------------------
# Connect DB
# -----------------------------------

conn = sqlite3.connect(DB_PATH)

print("Connected to database.")

# -----------------------------------
# Queries
# -----------------------------------

nps_query = """
SELECT
    account_id,
    AVG(nps_score) AS avg_nps
FROM nps_scores
GROUP BY account_id
"""

adoption_query = """
SELECT
    account_id,
    AVG(feature_adoption_pct) AS avg_adoption
FROM usage_metrics
GROUP BY account_id
"""

resolution_query = """
SELECT
    account_id,
    AVG(resolution_hours) AS avg_resolution
FROM support_tickets
WHERE resolution_hours IS NOT NULL
GROUP BY account_id
"""

p1_query = """
SELECT
    account_id,
    COUNT(*) AS open_p1
FROM support_tickets
WHERE severity = 'P1'
AND status IN ('Open', 'In Progress')
GROUP BY account_id
"""

# -----------------------------------
# Load DataFrames
# -----------------------------------

nps_df = pd.read_sql_query(nps_query, conn)
adoption_df = pd.read_sql_query(adoption_query, conn)
resolution_df = pd.read_sql_query(resolution_query, conn)
p1_df = pd.read_sql_query(p1_query, conn)

# -----------------------------------
# Merge Data
# -----------------------------------

health_df = nps_df.merge(
    adoption_df,
    on="account_id",
    how="left"
)

health_df = health_df.merge(
    resolution_df,
    on="account_id",
    how="left"
)

health_df = health_df.merge(
    p1_df,
    on="account_id",
    how="left"
)

health_df["open_p1"] = health_df["open_p1"].fillna(0)

# -----------------------------------
# Scoring Functions
# -----------------------------------

def score_nps(nps):
    if nps >= 8:
        return 30
    elif nps >= 6:
        return 20
    return 10

def score_adoption(adoption):
    if adoption >= 60:
        return 30
    elif adoption >= 40:
        return 20
    return 10

def score_resolution(hours):
    if hours < 100:
        return 20
    elif hours < 250:
        return 10
    return 5

def score_p1(count):
    if count == 0:
        return 20
    return 5

# -----------------------------------
# Calculate Scores
# -----------------------------------

health_df["nps_score_component"] = health_df["avg_nps"].apply(score_nps)

health_df["adoption_score_component"] = health_df["avg_adoption"].apply(score_adoption)

health_df["resolution_score_component"] = health_df["avg_resolution"].apply(score_resolution)

health_df["p1_score_component"] = health_df["open_p1"].apply(score_p1)

health_df["health_score"] = (
    health_df["nps_score_component"]
    + health_df["adoption_score_component"]
    + health_df["resolution_score_component"]
    + health_df["p1_score_component"]
)

# -----------------------------------
# Risk Classification
# -----------------------------------

def classify_risk(score):
    if score >= 80:
        return "Healthy"
    elif score >= 60:
        return "Moderate Risk"
    return "High Risk"

health_df["risk_level"] = health_df["health_score"].apply(classify_risk)

# -----------------------------------
# Export CSV
# -----------------------------------

output_columns = [
    "account_id",
    "avg_nps",
    "avg_adoption",
    "avg_resolution",
    "open_p1",
    "health_score",
    "risk_level"
]

output_df = health_df[output_columns]

output_path = OUTPUT_DIR / "health_scores.csv"

output_df.to_csv(output_path, index=False)

print("\nHealth scores generated successfully!")
print(f"\nSaved to: {output_path}")

conn.close()