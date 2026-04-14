from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import storage
from utils import bmi_category, calculate_bmi, validate_inputs


def run() -> None:
    assert round(calculate_bmi(170, 65), 2) == 22.49
    assert bmi_category(17.0)[0] == "Underweight"
    assert bmi_category(22.0)[0] == "Normal"
    assert bmi_category(27.0)[0] == "Overweight"
    assert bmi_category(33.0)[0] == "Obese"

    assert validate_inputs("Alex", "170", "70")[0] is True
    assert validate_inputs("", "170", "70")[0] is False
    assert validate_inputs("Alex", "49", "70")[0] is False
    assert validate_inputs("Alex", "170", "19")[0] is False

    with TemporaryDirectory() as temp_dir:
        temp_file = Path(temp_dir) / "bmi_data.json"
        storage.DATA_FILE = temp_file

        records = storage.load_records()
        assert records == []

        records = storage.add_record(
            {
                "name": "Alex",
                "height_cm": 170,
                "weight_kg": 70,
                "bmi": 24.22,
                "category": "Normal",
                "date": "2026-04-13 10:00:00",
            }
        )
        assert len(records) == 1
        assert records[0]["name"] == "Alex"

    fig, axis = plt.subplots()
    axis.plot([1, 2, 3], [22, 23, 24])
    fig.savefig("matplotlib_smoke.png")
    plt.close(fig)

    print("All smoke tests passed.")


if __name__ == "__main__":
    run()
