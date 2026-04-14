from __future__ import annotations

from typing import Tuple


CATEGORY_COLORS = {
    "Underweight": (0.22, 0.47, 0.90, 1),
    "Normal": (0.19, 0.68, 0.32, 1),
    "Overweight": (1.00, 0.55, 0.00, 1),
    "Obese": (0.85, 0.16, 0.11, 1),
}


def calculate_bmi(height_cm: float, weight_kg: float) -> float:
    """Calculate BMI given height in centimeters and weight in kilograms."""
    height_m = height_cm / 100
    return weight_kg / (height_m * height_m)


def bmi_category(bmi: float) -> Tuple[str, Tuple[float, float, float, float]]:
    """Return BMI category and associated RGBA color."""
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    return category, CATEGORY_COLORS[category]


def validate_inputs(name: str, height_text: str, weight_text: str) -> Tuple[bool, str]:
    """Validate user input and return (is_valid, error_message)."""
    name = name.strip()
    if not name:
        return False, "Name is required."

    if not height_text.strip() or not weight_text.strip():
        return False, "Height and weight are required."

    try:
        height = float(height_text)
    except ValueError:
        return False, "Height must be a number."

    try:
        weight = float(weight_text)
    except ValueError:
        return False, "Weight must be a number."

    if not 50 <= height <= 250:
        return False, "Height must be between 50 and 250 cm."

    if not 20 <= weight <= 300:
        return False, "Weight must be between 20 and 300 kg."

    return True, ""
