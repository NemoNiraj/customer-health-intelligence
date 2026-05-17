from fastapi import FastAPI
import json
from pathlib import Path

app = FastAPI()

OUTPUT_PATH = Path(__file__).resolve().parent.parent / "outputs" / "alerts.json"


@app.get("/")
def home():
    return {
        "status": "running",
        "endpoints": ["/alerts"]
    }
@app.get("/alerts")
def get_alerts():
    if not OUTPUT_PATH.exists():
        return {"error": "alerts.json not found"}

    with open(OUTPUT_PATH, "r") as f:
        data = json.load(f)

    return {
        "count": len(data),
        "alerts": data
    }