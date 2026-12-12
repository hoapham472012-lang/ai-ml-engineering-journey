"""Rule-based human activity detection."""

import math


def detect_activity(speed: float) -> str:
    """Classify human activity based on speed in mph."""

    if not math.isfinite(speed) or speed < 0:
        return "INVALID"

    if speed == 0:
        return "STANDING"

    if speed < 4:
        return "WALKING"

    if speed < 12:
        return "RUNNING"

    return "BIKING"


if __name__ == "__main__":
    try:
        speed = float(input("Enter speed (mph): "))
        result = detect_activity(speed)

        print("Activity:", result)

    except ValueError:
        print("Activity: INVALID")