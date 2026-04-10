import csv
from pathlib import Path

def load_leads(filepath: str) -> list[dict]:
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"CSV not found: {filepath}")
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        leads = [row for row in reader]
    print(f"[loader] Loaded {len(leads)} leads.")
    return leads