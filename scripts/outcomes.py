"""Summarise user-observed outcomes from an explicitly supplied local CSV."""

import argparse
import csv
from collections import Counter
from pathlib import Path

FIELDS = ["id", "audience", "used", "met_brief", "worth_effort"]
AUDIENCES = ("tech", "study", "decisions")


def read_reviews(path: Path) -> dict[str, Counter[str]]:
    counts: dict[str, Counter[str]] = {
        group: Counter() for group in ("all", *AUDIENCES)
    }
    seen: set[str] = set()
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        if next(reader, None) != FIELDS:
            raise ValueError("Expected header " + ",".join(FIELDS))
        for row in reader:
            location = f"Line {reader.line_num}"
            if len(row) != len(FIELDS):
                raise ValueError(f"{location} needs five fields")
            key, audience, *answers = (cell.strip().lower() for cell in row)
            if not key or key in seen:
                raise ValueError(f"{location} needs a unique, nonempty ID")
            if audience not in AUDIENCES:
                raise ValueError(f"{location} needs tech, study or decisions")
            if any(answer not in {"yes", "no", ""} for answer in answers):
                raise ValueError(f"{location} needs yes, no or a blank answer")
            seen.add(key)
            if "no" in answers:
                outcome = "miss"
            elif "" in answers:
                outcome = "pending"
            else:
                outcome = "helped"
            counts[audience][outcome] += 1
            counts["all"][outcome] += 1
    if not seen:
        raise ValueError("Add at least one invocation before calculating a rate")
    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    args = parser.parse_args()
    try:
        counts = read_reviews(args.csv_path)
    except (OSError, UnicodeError, csv.Error):
        parser.error("Cannot read reviews. Check the file and UTF-8 CSV format.")
    except ValueError as exc:
        parser.error(str(exc))

    print("Observed useful changes per recorded invocation. Target 95%.")
    for group, results in counts.items():
        total = results.total()
        if total:
            n = results["helped"]
            below = 100 * n < 95 * total
            rate = f"{n / total:.2%}"
            if below and rate == "95.00%":
                rate = "<95%"
            label = "below 95%" if below else "at least 95%"
            print(
                f"{group}  {n}/{total}  {rate}  pending {results['pending']}  "
                f"misses {results['miss']}  {label} in sample"
            )
    print(
        "Pending cases count in the denominator. The sample describes recorded uses only."
    )


if __name__ == "__main__":
    main()
