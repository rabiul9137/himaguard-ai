
from fastapi import FastAPI, HTTPException
from typing import Literal

from ai_engine.sensor_simulator import generate_sensor_readings
from ai_engine.risk_engine import calculate_risk
from alerts.alert_manager import generate_alert, get_alert_history


app = FastAPI(
    title="HimaGuard AI API",
    description="Experimental landslide risk monitoring prototype",
    version="1.0.0",
)


@app.get("/")
def home():
    return {
        "project": "HimaGuard AI",
        "message": "Mountain Landslide Early Warning Prototype",
        "status": "running",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "project": "HimaGuard AI",
    }


@app.get("/sensor")
def get_sensor_data(
    scenario: Literal["low", "moderate", "high", "critical"] = "high"
):
    return generate_sensor_readings(scenario)


@app.get("/predict")
def predict_risk(
    scenario: Literal["low", "moderate", "high", "critical"] = "high"
):
    try:
        sensor_data = generate_sensor_readings(scenario)

        risk_result = calculate_risk(sensor_data)

        alert_result = generate_alert(risk_result)

        return {
            "sensor_data": sensor_data,
            "risk_assessment": risk_result,
            "alert": alert_result,
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@app.get("/alerts")
def get_alerts():
    try:
        history = get_alert_history()

        return {
            "total_alerts": len(history),
            "alerts": history,
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
