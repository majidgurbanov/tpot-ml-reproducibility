"""Summarize published aggregate tables; no model training or raw-data access."""
from pathlib import Path
import csv, json
root = Path(__file__).resolve().parents[1]
for path in sorted((root / "results").glob("*.csv")):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    print(json.dumps({"file": path.name, "rows": len(rows), "columns": list(rows[0]) if rows else []}))
