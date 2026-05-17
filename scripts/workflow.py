import sqlite3
import pandas as pd
import json
from pathlib import Path
from datetime import datetime

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "customer_health.db"
OUTPUT_PATH = BASE_DIR / "outputs" / "alerts.json"

# -----------------------------
# Connect Database
# -----------------------------
conn = sqlite3.connect(DB_PATH)

# -----------------------------
# Load Data
# -----------------------------
tickets_df = pd.read_sql(
    "SELECT * FROM support_tickets",
    conn
)

usage_df = pd.read_sql(
    "SELECT * FROM usage_metrics",
    conn
)

nps_df = pd.read_sql(
    "SELECT * FROM nps_scores",
    conn
)

accounts_df = pd.read_sql(
    "SELECT * FROM accounts",
    conn
)

meeting_df = pd.read_sql(
    "SELECT * FROM meeting_notes",
    conn
)

# -----------------------------
# Risk Detection
# -----------------------------
alerts = []

# -----------------------------
# Rule 1:
# Open P1 Ticket
# -----------------------------
p1_accounts = tickets_df[
    (tickets_df["severity"] == "P1") &
    (tickets_df["status"] == "Open")
]

for _, row in p1_accounts.iterrows():

    account_id = row["account_id"]

    account_name = accounts_df[
        accounts_df["account_id"] == account_id
    ]["account_name"].values[0]

    alert = {
        "account_id": int(account_id),
        "account_name": account_name,
        "risk_type": "Support Escalation",
        "severity": "High",
        "reason": "Open P1 support ticket detected",
        "created_at": datetime.now().isoformat()
    }

    alerts.append(alert)

# -----------------------------
# Rule 2:
# Low NPS
# -----------------------------
avg_nps = nps_df.groupby("account_id")["nps_score"].mean()

for account_id, score in avg_nps.items():

    if score < 5:

        account_name = accounts_df[
            accounts_df["account_id"] == account_id
        ]["account_name"].values[0]

        alert = {
            "account_id": int(account_id),
            "account_name": account_name,
            "risk_type": "Customer Satisfaction Risk",
            "severity": "Medium",
            "reason": f"Low average NPS score: {score:.2f}",
            "created_at": datetime.now().isoformat()
        }

        alerts.append(alert)

# -----------------------------
# Rule 3:
# Low Feature Adoption
# -----------------------------
avg_adoption = usage_df.groupby(
    "account_id"
)["feature_adoption_pct"].mean()

for account_id, adoption in avg_adoption.items():

    if adoption < 40:

        account_name = accounts_df[
            accounts_df["account_id"] == account_id
        ]["account_name"].values[0]

        alert = {
            "account_id": int(account_id),
            "account_name": account_name,
            "risk_type": "Low Product Adoption",
            "severity": "Medium",
            "reason": f"Feature adoption only {adoption:.2f}%",
            "created_at": datetime.now().isoformat()
        }

        alerts.append(alert)

# -----------------------------
# Rule 4:
# Negative Meeting Sentiment
# -----------------------------
negative_keywords = [
    "frustrated",
    "escalation",
    "unhappy",
    "churn",
    "disappointed"
]

for _, row in meeting_df.iterrows():

    notes = str(row.get("notes", "")).lower()

    if any(keyword in notes for keyword in negative_keywords):

        account_id = row["account_id"]

        account_name = accounts_df[
            accounts_df["account_id"] == account_id
        ]["account_name"].values[0]

        alert = {
            "account_id": int(account_id),
            "account_name": account_name,
            "risk_type": "Negative Customer Sentiment",
            "severity": "High",
            "reason": "Negative sentiment detected in meeting notes",
            "created_at": datetime.now().isoformat()
        }

        alerts.append(alert)

# -----------------------------
# Remove Duplicate Alerts
# -----------------------------
unique_alerts = []

seen = set()

for alert in alerts:

    key = (
        alert["account_id"],
        alert["risk_type"]
    )

    if key not in seen:
        seen.add(key)
        unique_alerts.append(alert)

# -----------------------------
# Save Alerts
# -----------------------------
with open(OUTPUT_PATH, "w") as f:
    json.dump(unique_alerts, f, indent=4)

print(f"\nGenerated {len(unique_alerts)} alerts.")

print(f"\nAlerts saved to:\n{OUTPUT_PATH}")

conn.close()