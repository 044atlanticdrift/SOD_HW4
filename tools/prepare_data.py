import argparse
from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parents[1]


def prepare(input_path: Path, output_path: Path) -> None:
    rides = pd.read_csv(
        input_path,
        usecols=["started_at", "start_hour", "member_casual", "duration_minutes"],
        parse_dates=["started_at"],
    )
    january = rides["started_at"].between(
        pd.Timestamp("2024-01-01"), pd.Timestamp("2024-02-01"), inclusive="left"
    )
    hourly = rides.loc[january].groupby(
        ["start_hour", "member_casual"], as_index=False,
    ).agg(
        trip_count=("duration_minutes", "size"),
        mean_duration_min=("duration_minutes", "mean"),
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    hourly.to_csv(output_path, index=False, float_format="%.6f")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Собрать почасовые агрегаты из очищенных поездок.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, default=PROJECT_DIR / "data/clean.csv")
    args = parser.parse_args()
    prepare(args.input, args.output)
