#!/usr/bin/env python3
import argparse
import csv
import os


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize QC table")
    parser.add_argument("--table", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    total = 0
    with_qc = 0

    with open(args.table, "r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        for row in reader:
            total += 1
            if (row.get("fragment_qc_source") or "").strip():
                with_qc += 1

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["metric", "value"], delimiter="\t")
        writer.writeheader()
        writer.writerow({"metric": "samples_total", "value": total})
        writer.writerow({"metric": "samples_with_fragment_qc", "value": with_qc})


if __name__ == "__main__":
    main()
