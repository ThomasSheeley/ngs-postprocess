#!/usr/bin/env python3
import argparse
import csv
import os


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse fragment QC outputs (best-effort)")
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--inferred", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    rows = []
    with open(args.inferred, "r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        for row in reader:
            sample_id = (row.get("sample_id") or "").strip()
            rows.append({
                "sample_id": sample_id,
                "fragment_qc_source": "",
                "notes": ""
            })

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["sample_id", "fragment_qc_source", "notes"], delimiter="\t")
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


if __name__ == "__main__":
    main()
