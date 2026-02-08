#!/usr/bin/env python3
import argparse
import csv
import os


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a dataset README from output manifest")
    parser.add_argument("--output-manifest", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    samples = 0
    with_peaks = 0
    with_bigwig = 0

    with open(args.output_manifest, "r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        for row in reader:
            samples += 1
            if (row.get("standardized_peaks_bed_gz") or "").strip():
                with_peaks += 1
            if (row.get("standardized_bigwig") or "").strip():
                with_bigwig += 1

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write("# ngs-postprocess report\n\n")
        handle.write(f"Samples: {samples}\n\n")
        handle.write(f"Samples with standardized peaks: {with_peaks}\n\n")
        handle.write(f"Samples with standardized bigWig: {with_bigwig}\n\n")
        handle.write("This report is best-effort and may contain empty fields for missing artifacts.\n")


if __name__ == "__main__":
    main()
