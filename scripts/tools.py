import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "customer_health.db"


def run_query(query):
    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df.to_dict(orient="records")


# -----------------------------
# TOOL 1
# -----------------------------
def get_account_overview(account_name):

    query = f"""
    SELECT *
    FROM accounts
    WHERE account_name = '{account_name}'
    """

    return run_query(query)


# -----------------------------
# TOOL 2
# -----------------------------
def get_open_tickets(account_name):

    query = f"""
    SELECT *
    FROM support_tickets
    WHERE account_id = (
        SELECT account_id
        FROM accounts
        WHERE account_name = '{account_name}'
    )
    AND status IN ('Open', 'In Progress')
    """

    return run_query(query)


# -----------------------------
# TOOL 3
# -----------------------------
def get_usage_metrics(account_name):

    query = f"""
    SELECT *
    FROM usage_metrics
    WHERE account_id = (
        SELECT account_id
        FROM accounts
        WHERE account_name = '{account_name}'
    )
    """

    return run_query(query)


# -----------------------------
# TOOL 4
# -----------------------------
def get_nps_scores(account_name):

    query = f"""
    SELECT *
    FROM nps_scores
    WHERE account_id = (
        SELECT account_id
        FROM accounts
        WHERE account_name = '{account_name}'
    )
    """

    return run_query(query)


# -----------------------------
# TOOL 5
# -----------------------------
def get_meeting_notes(account_name):

    query = f"""
    SELECT *
    FROM meeting_notes
    WHERE account_id = (
        SELECT account_id
        FROM accounts
        WHERE account_name = '{account_name}'
    )
    """

    return run_query(query)


# -----------------------------
# 6. get_at_risk_accounts
#    -> Returns accounts likely to churn
# -----------------------------

def get_at_risk_accounts():

    conn = sqlite3.connect(DB_PATH)

    query = """
    SELECT
        a.account_name,
        AVG(n.nps_score) AS avg_nps,
        COUNT(t.ticket_id) AS open_tickets,
        AVG(u.feature_adoption_pct) AS feature_adoption
    FROM accounts a

    LEFT JOIN nps_scores n
        ON a.account_id = n.account_id

    LEFT JOIN support_tickets t
        ON a.account_id = t.account_id
        AND t.status IN ('Open', 'In Progress')

    LEFT JOIN usage_metrics u
        ON a.account_id = u.account_id

    GROUP BY a.account_id
    """

    df = pd.read_sql(query, conn)

    conn.close()

    risky_accounts = []

    for _, row in df.iterrows():

        risk_score = 0

        if row["avg_nps"] < 6:
            risk_score += 1

        if row["open_tickets"] > 3:
            risk_score += 1

        if row["feature_adoption"] < 50:
            risk_score += 1

        if risk_score >= 2:
            risky_accounts.append({
                "account_name": row["account_name"],
                "avg_nps": row["avg_nps"],
                "open_tickets": row["open_tickets"],
                "feature_adoption": row["feature_adoption"],
                "risk_level": "HIGH"
            })

    return risky_accounts


import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "customer_health.db"

def get_customer_360(account_name):

    conn = sqlite3.connect(DB_PATH)

    # -----------------------------
    # Account
    # -----------------------------
    account_query = f"""
    SELECT *
    FROM accounts
    WHERE account_name = '{account_name}'
    """

    # -----------------------------
    # Tickets
    # -----------------------------
    tickets_query = f"""
    SELECT *
    FROM support_tickets
    WHERE account_id = (
        SELECT account_id
        FROM accounts
        WHERE account_name = '{account_name}'
    )
    """

    # -----------------------------
    # Usage
    # -----------------------------
    usage_query = f"""
    SELECT *
    FROM usage_metrics
    WHERE account_id = (
        SELECT account_id
        FROM accounts
        WHERE account_name = '{account_name}'
    )
    """

    # -----------------------------
    # NPS
    # -----------------------------
    nps_query = f"""
    SELECT *
    FROM nps_scores
    WHERE account_id = (
        SELECT account_id
        FROM accounts
        WHERE account_name = '{account_name}'
    )
    """

    # -----------------------------
    # Meetings
    # -----------------------------
    meeting_query = f"""
    SELECT *
    FROM meeting_notes
    WHERE account_id = (
        SELECT account_id
        FROM accounts
        WHERE account_name = '{account_name}'
    )
    """

    account_df = pd.read_sql(account_query, conn)
    tickets_df = pd.read_sql(tickets_query, conn)
    usage_df = pd.read_sql(usage_query, conn)
    nps_df = pd.read_sql(nps_query, conn)
    meeting_df = pd.read_sql(meeting_query, conn)

    conn.close()

    return {
        "account": account_df.to_dict(orient="records"),
        "tickets": tickets_df.to_dict(orient="records"),
        "usage": usage_df.to_dict(orient="records"),
        "nps": nps_df.to_dict(orient="records"),
        "meetings": meeting_df.to_dict(orient="records")
    }
    
# -----------------------------
# TOOL REGISTRY
# -----------------------------
TOOL_REGISTRY = {
    "get_account_overview": get_account_overview,
    "get_open_tickets": get_open_tickets,
    "get_usage_metrics": get_usage_metrics,
    "get_nps_scores": get_nps_scores,
    "get_meeting_notes": get_meeting_notes,
    "get_customer_360": get_customer_360,
    "get_at_risk_accounts": get_at_risk_accounts
}

