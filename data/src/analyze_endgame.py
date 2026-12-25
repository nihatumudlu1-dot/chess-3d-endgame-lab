import csv
from pathlib import Path


def run_report(csv_path: str = "data/endgame_heatmap.csv") -> None:
    rows = list(csv.DictReader(Path(csv_path).open(encoding="utf-8")))
    total = len(rows)
    blunders = sum(int(r["blunder"]) for r in rows)
    low_clock_blunders = sum(
        int(r["blunder"]) for r in rows if float(r["clock_sec"]) <= 15.0
    )
    print(f"Moves analyzed: {total}")
    print(f"Total blunders: {blunders}")
    print(f"Blunders <= 15s: {low_clock_blunders}")


if __name__ == "__main__":
    run_report()
