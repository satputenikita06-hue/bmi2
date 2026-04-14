from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

DATA_FILE = Path(__file__).resolve().parent / "bmi_data.json"


def _ensure_data_file() -> None:
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")


def load_records() -> List[Dict]:
    _ensure_data_file()
    try:
        raw = DATA_FILE.read_text(encoding="utf-8")
        data = json.loads(raw)
        if isinstance(data, list):
            return data
    except (json.JSONDecodeError, OSError):
        pass
    return []


def save_records(records: List[Dict]) -> None:
    DATA_FILE.write_text(json.dumps(records, indent=2), encoding="utf-8")


def add_record(record: Dict) -> List[Dict]:
    records = load_records()
    records.append(record)
    save_records(records)
    return records
