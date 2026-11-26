
import json
import argparse

from ai_engine.sensor_simulator import generate_sensor_readings


def normalize(value, maximum):
    """Convert a sensor value into a 0-100 scale."""
    return min(max(value / maximum, 0), 1) * 100


def calculate_risk(readings):
    """
    Explainable prototype risk-scoring engine.

    IMPORTANT:
    These weights and thresholds are demonstration assumptions.
    They are not scientifically validated landslide thresholds.
    """

    sensors = readings["sensors"]

    # Normalize sensor readings
    rainfall_score = normalize(
        sensors["rainfall_mm_hr"], 150
    )

    soil_score = normalize(
        sensors["soil_moisture_percent"], 100
    )

    movement_score = normalize(
        sensors["ground_movement_mm_hr"], 20
    )

    vibration_score = normalize(
        sensors["vibration_level"], 1
    )

    # Weighted risk score
    risk_score = (
        rainfall_score * 0.30
        + soil_score * 0.25
        + movement_score * 0.30
        + vibration_score * 0.15
    )

    risk_score = round(risk_score, 2)

    # Risk classification for prototype demonstration
    if risk_score < 25:
        risk_level = "LOW"
    elif risk_score < 50:
        risk_level = "MODERATE"
    elif risk_score < 75:
        risk_level = "HIGH"
    else:
        risk_level = "CRITICAL"

    # Explain the major contributing factors
    components = {
        "rainfall": round(rainfall_score, 2),
        "soil_moisture": round(soil_score, 2),
        "ground_movement": round(movement_score, 2),
        "vibration": round(vibration_score, 2),
    }

    main_factor = max(components, key=components.get)

    explanations = {
        "rainfall": "High rainfall contribution",
        "soil_moisture": "High soil moisture contribution",
        "ground_movement": "Significant ground movement contribution",
        "vibration": "Elevated vibration contribution",
    }

    result = {
        "region": readings["demo_region"],
        "data_type": readings["data_type"],
        "risk_score": risk_score,
        "risk_level": risk_level,
        "main_contributing_factor": main_factor,
        "explanation": explanations[main_factor],
        "component_scores": components,
        "model_type": "Explainable weighted scoring prototype",
        "warning": (
            "Experimental demonstration only. "
            "Not validated for real-world emergency decisions."
        ),
    }

    return result


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="HimaGuard AI Risk Engine"
    )

    parser.add_argument(
        "--scenario",
        choices=["low", "moderate", "high", "critical"],
        default="high",
    )

    args = parser.parse_args()

    # Generate simulated sensor readings
    sensor_data = generate_sensor_readings(args.scenario)

    # Calculate risk
    prediction = calculate_risk(sensor_data)

    print("\n===== HIMAGUARD AI RISK ENGINE =====")
    print(json.dumps(prediction, indent=4))
