
import random
import json
from datetime import datetime, timezone


def generate_sensor_readings(scenario="high"):
    """
    Generate simulated mountain monitoring sensor readings.
    These are demo values, not real field measurements.
    """

    scenarios = {
        "low": {
            "rainfall_mm_hr": (0, 10),
            "soil_moisture_percent": (20, 45),
            "ground_movement_mm_hr": (0, 1),
            "vibration_level": (0.0, 0.2),
        },

        "moderate": {
            "rainfall_mm_hr": (20, 35),
            "soil_moisture_percent": (55, 65),
            "ground_movement_mm_hr": (2, 4),
            "vibration_level": (0.3, 0.45),
        },

        "high": {
            "rainfall_mm_hr": (35, 80),
            "soil_moisture_percent": (65, 85),
            "ground_movement_mm_hr": (4, 10),
            "vibration_level": (0.4, 0.7),
        },

        "critical": {
            "rainfall_mm_hr": (80, 150),
            "soil_moisture_percent": (85, 100),
            "ground_movement_mm_hr": (10, 20),
            "vibration_level": (0.7, 1.0),
        },
    }

    if scenario not in scenarios:
        raise ValueError(
            "Scenario must be low, moderate, high, or critical"
        )

    ranges = scenarios[scenario]

    readings = {
        "timestamp": datetime.now(timezone.utc).isoformat(),

        "demo_region": "Rasuwa / Bhote Koshi, Nepal",

        "data_type": "SIMULATED",

        "scenario": scenario,

        "sensors": {
            "rainfall_mm_hr": round(
                random.uniform(*ranges["rainfall_mm_hr"]), 2
            ),

            "soil_moisture_percent": round(
                random.uniform(*ranges["soil_moisture_percent"]), 2
            ),

            "ground_movement_mm_hr": round(
                random.uniform(*ranges["ground_movement_mm_hr"]), 2
            ),

            "vibration_level": round(
                random.uniform(*ranges["vibration_level"]), 3
            ),
        },
    }

    return readings


if __name__ == "__main__":

    import argparse

    parser = argparse.ArgumentParser(
        description="HimaGuard AI Sensor Simulator"
    )

    parser.add_argument(
        "--scenario",
        choices=["low", "moderate", "high", "critical"],
        default="high",
        help="Select a simulated sensor scenario",
    )

    args = parser.parse_args()

    data = generate_sensor_readings(args.scenario)

    print("\n===== HIMAGUARD AI SENSOR SIMULATOR =====")

    print(json.dumps(data, indent=4))
