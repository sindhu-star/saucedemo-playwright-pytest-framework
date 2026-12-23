"""Loading helpers for test data."""

import json
from pathlib import Path
from typing import Any


DATA_FILE = Path(__file__).resolve().parents[1] / "test_data" / "test_data.json"


def load_test_data() -> dict[str, Any]:
    """Load the project test data JSON file."""
    with DATA_FILE.open(encoding="utf-8") as data_file:
        loaded_data = json.load(data_file)
    if not isinstance(loaded_data, dict):
        raise ValueError(f"Expected a JSON object in {DATA_FILE}")
    return loaded_data
