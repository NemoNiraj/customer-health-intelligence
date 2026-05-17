import sqlite3
import pandas as pd
from pathlib import Path

# -----------------------------
# Database Path
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "customer_health.db"

# -----------------------------
# Connect to SQLite
# -----------------------------
conn = sqlite3.connect(DB_PATH)

print("Connected to database.")

# -----------------------------
# Query 1:
# Open P1 Tickets
# -----------------------------
query_1 = """
SELECT
    account_id,
    COUNT(*) AS open_p1_tickets
FROM support_tickets
WHERE severity = 'P1'
AND status = 'Open'
GROUP BY account_id;
"""

p1_df = pd.read_sql(query_1, conn)

print("\n=== Open P1 Tickets ===")
print(p1_df)

# -----------------------------
# Query 2:
# Average Resolution Time
# -----------------------------
query_2 = """
SELECT
    account_id,
    AVG(resolution_hours) AS avg_resolution_hours
FROM support_tickets
WHERE resolution_hours IS NOT NULL
GROUP BY account_id;
"""

resolution_df = pd.read_sql(query_2, conn)

print("\n=== Average Resolution Time ===")
print(resolution_df)

# -----------------------------
# Query 3:
# Average NPS
# -----------------------------
query_3 = """
SELECT
    account_id,
    AVG(nps_score) AS avg_nps
FROM nps_scores
GROUP BY account_id;
"""

nps_df = pd.read_sql(query_3, conn)

print("\n=== Average NPS ===")
print(nps_df)

# -----------------------------
# Query 4:
# Feature Adoption Risk
# -----------------------------
query_4 = """
SELECT
    account_id,
    AVG(feature_adoption_pct) AS avg_feature_adoption
FROM usage_metrics
GROUP BY account_id
HAVING avg_feature_adoption < 40;
"""

adoption_df = pd.read_sql(query_4, conn)

print("\n=== Low Feature Adoption Accounts ===")
print(adoption_df)

conn.close()

print("\nDatabase connection closed.")