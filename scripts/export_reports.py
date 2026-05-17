import sqlite3
import pandas as pd
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "customer_health.db"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# Connect DB
conn = sqlite3.connect(DB_PATH)

print("Connected to database.")

# -----------------------------
# Open P1 Tickets
# -----------------------------
open_p1_query = """
SELECT
    account_id,
    COUNT(*) AS open_p1_tickets
FROM support_tickets
WHERE severity = 'P1'
AND status IN ('Open', 'In Progress')
GROUP BY account_id
"""

open_p1_df = pd.read_sql_query(open_p1_query, conn)

open_p1_df.to_csv(
    OUTPUT_DIR / "open_p1_tickets.csv",
    index=False
)

print("Exported open_p1_tickets.csv")

# -----------------------------
# Average Resolution Time
# -----------------------------
resolution_query = """
SELECT
    account_id,
    AVG(resolution_hours) AS avg_resolution_hours
FROM support_tickets
WHERE resolution_hours IS NOT NULL
GROUP BY account_id
"""

resolution_df = pd.read_sql_query(resolution_query, conn)

resolution_df.to_csv(
    OUTPUT_DIR / "avg_resolution_time.csv",
    index=False
)

print("Exported avg_resolution_time.csv")

# -----------------------------
# Average NPS
# -----------------------------
nps_query = """
SELECT
    account_id,
    AVG(nps_score) AS avg_nps
FROM nps_scores
GROUP BY account_id
"""

nps_df = pd.read_sql_query(nps_query, conn)

nps_df.to_csv(
    OUTPUT_DIR / "avg_nps.csv",
    index=False
)

print("Exported avg_nps.csv")

# -----------------------------
# Low Feature Adoption
# -----------------------------
adoption_query = """
SELECT
    account_id,
    AVG(feature_adoption_pct) AS avg_feature_adoption
FROM usage_metrics
GROUP BY account_id
HAVING avg_feature_adoption < 40
"""

adoption_df = pd.read_sql_query(adoption_query, conn)

adoption_df.to_csv(
    OUTPUT_DIR / "low_feature_adoption.csv",
    index=False
)

print("Exported low_feature_adoption.csv")

# -----------------------------
# Alerts Export
# -----------------------------
alerts_query = """
SELECT *
FROM accounts
"""

accounts_df = pd.read_sql_query(alerts_query, conn)

accounts_df.to_csv(
    OUTPUT_DIR / "accounts.csv",
    index=False
)

print("Exported accounts.csv")

# Close connection
conn.close()

print("\nAll reporting CSVs generated successfully!")