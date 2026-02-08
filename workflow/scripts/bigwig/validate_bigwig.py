#!/usr/bin/env python3
import argparse
import csv
import os
import shutil
import sys


def warn(message: str) -> None:
    print(f"WARN: {message}", file=sys.stderr)


def find_bigwig(inferred_path: str, sample_id: str) -> str:
    with open(inferred_path, "r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        for row in reader:
            if (row.get("sample_id") or "").strip() == sample_id:
                return (row.get("bigwig") or "").strip()
    return ""


def write_empty(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(b"")


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate or copy bigWig")
    parser.add_argument("--inferred", required=True)
    parser.add_argument("--sample-id", required=True)
    parser.add_argument("--out-bw", required=True)
    args = parser.parse_args()

    bw_path = find_bigwig(args.inferred, args.sample_id)
    if not bw_path or not os.path.exists(bw_path):
        warn(f"No bigWig found for sample {args.sample_id}; writing empty placeholder")
        write_empty(args.out_bw)
        return

    os.makedirs(os.path.dirname(args.out_bw), exist_ok=True)
    shutil.copy2(bw_path, args.out_bw)


if __name__ == "__main__":
    main()
