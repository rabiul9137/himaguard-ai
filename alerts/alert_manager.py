
import json
from pathlib import Path
from datetime import datetime, timezone


ALERT_HISTORY_FILE = Path(__file__).parent / "alert_history.json"


def save_alert(alert):
    """Save an alert permanently in the JSON history file."""

    try:
        if ALERT_HISTORY_FILE.exists():
            content = ALERT_HISTORY_FILE.read_text(encoding="utf-8")
            history = json.loads(content) if content.strip() else []
        else:
            history = []

        if not isinstance(history, list):
            history = []

    except (json.JSONDecodeError, OSError):
        history = []

    history.append(alert)

    ALERT_HISTORY_FILE.write_text(
        json.dumps(history, indent=4),
        encoding="utf-8"
    )


def get_alert_history():
    """Return previously saved alerts."""

    if not ALERT_HISTORY_FILE.exists():
        return []

    try:
        content = ALERT_HISTORY_FILE.read_text(encoding="utf-8")
        return json.loads(content) if content.strip() else []
    except (json.JSONDecodeError, OSError):
        return []


def generate_alert(risk_result):
    """Generate and save an alert based on the risk level."""

    risk_level = risk_result.get("risk_level", "UNKNOWN")
    risk_score = risk_result.get("risk_score", 0)

    alert = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "risk_level": risk_level,
        "risk_score": risk_score,
        "alert_status": "NO_ALERT",
        "message": "No immediate warning.",
        "data_type": "SIMULATED"
    }

    if risk_level == "CRITICAL":
        alert["alert_status"] = "CRITICAL_ALERT"
        alert["message"] = (
            "CRITICAL DEMONSTRATION WARNING: "
            "Very high simulated landslide risk detected. "
            "Immediate attention is required in this prototype."
        )

    elif risk_level == "HIGH":
        alert["alert_status"] = "HIGH_ALERT"
        alert["message"] = (
            "HIGH RISK WARNING: "
            "Elevated simulated landslide risk detected. "
            "Please monitor the situation."
        )

    elif risk_level == "MODERATE":
        alert["alert_status"] = "MODERATE_ALERT"
        alert["message"] = (
            "MODERATE RISK NOTICE: "
            "Continue monitoring simulated sensor readings."
        )

    elif risk_level == "LOW":
        alert["alert_status"] = "LOW_RISK"
        alert["message"] = "Low simulated landslide risk detected."

    save_alert(alert)

    return alert
