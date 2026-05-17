import json
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "outputs"

alerts_path = OUTPUT_DIR / "alerts.json"

with open(alerts_path, "r") as f:
    alerts = json.load(f)

def route(alert):
    if alert["risk_type"] == "Support Escalation":
        return "Escalation Team"
    if alert["risk_type"] == "Customer Satisfaction Risk":
        return "Customer Success Manager"
    if alert["risk_type"] == "Adoption Risk":
        return "Product Team"
    return "General Queue"

for alert in alerts:
    alert["route_to"] = route(alert)

output_path = OUTPUT_DIR / "routed_alerts.json"

with open(output_path, "w") as f:
    json.dump(alerts, f, indent=4)

print("Routing completed → routed_alerts.json created")