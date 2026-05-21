import json
from typing import Dict, List

from .config import DATA_FILE


def load_knowledge() -> List[Dict]:
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)
