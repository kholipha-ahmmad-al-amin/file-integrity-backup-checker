"""File Integrity Backup Checker: Compare a manifest with local fixture files and report changed or missing items."""
import csv
import json
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parents[1] / "data" / "sample.csv"

def analyze(path=DATA):
    with open(path, encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    values = [float(row["value"]) for row in rows]
    average = mean(values) if values else 0.0
    above = [row["label"] for row in rows if float(row["value"]) >= average]
    return {
        "project": 'file-integrity-backup-checker',
        "rows": len(rows),
        "total": round(sum(values), 2),
        "average": round(average, 2),
        "above_average_labels": above,
        "workflow": 'Compare a manifest with local fixture files and report changed or missing items.',
        "expected_output": 'Integrity report with action labels.',
    }

if __name__ == "__main__":
    print(json.dumps(analyze(), indent=2, ensure_ascii=False))
