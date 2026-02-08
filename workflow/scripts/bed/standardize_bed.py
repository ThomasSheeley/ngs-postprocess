#!/usr/bin/env python3
import argparse
import csv
import gzip
import os
import shutil
import subprocess
import sys


def warn(message: str) -> None:
    print(f"WARN: {message}", file=sys.stderr)


def find_peaks(inferred_path: str, sample_id: str) -> str:
    with open(inferred_path, "r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        for row in reader:
            if (row.get("sample_id") or "").strip() == sample_id:
                return (row.get("peaks") or "").strip()
    return ""


def write_empty(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("")


def standardize_bed(in_path: str, out_path: str) -> None:
    rows = []
    with open(in_path, "r", encoding="utf-8") as handle:
        for line in handle:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 3:
                continue
            while len(parts) < 6:
                parts.append(".")
            rows.append(parts[:6])

    rows.sort(key=lambda r: (r[0], int(r[1]) if r[1].isdigit() else 0))

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        for row in rows:
            handle.write("\t".join(row) + "\n")


def bgzip_and_tabix(bed_path: str, bed_gz: str, tbi_path: str) -> None:
    if shutil.which("bgzip") and shutil.which("tabix"):
        subprocess.run(["bgzip", "-f", "-c", bed_path], check=False, stdout=open(bed_gz, "wb"))
        subprocess.run(["tabix", "-f", "-p", "bed", bed_gz], check=False)
        if os.path.exists(bed_gz + ".tbi") and bed_gz + ".tbi" != tbi_path:
            os.replace(bed_gz + ".tbi", tbi_path)
        return

    warn("bgzip/tabix not found; using gzip and empty .tbi placeholder")
    with open(bed_path, "rb") as src, gzip.open(bed_gz, "wb") as dest:
        dest.write(src.read())
    write_empty(tbi_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Standardize BED peaks to BED6 and bgzip/tabix")
    parser.add_argument("--inferred", required=True)
    parser.add_argument("--sample-id", required=True)
    parser.add_argument("--out-bed", required=True)
    parser.add_argument("--out-bed-gz", required=True)
    parser.add_argument("--out-tbi", required=True)
    args = parser.parse_args()

    peaks_path = find_peaks(args.inferred, args.sample_id)

    if not peaks_path or not os.path.exists(peaks_path):
        warn(f"No peaks found for sample {args.sample_id}; writing empty outputs")
        write_empty(args.out_bed)
        bgzip_and_tabix(args.out_bed, args.out_bed_gz, args.out_tbi)
        return

    standardize_bed(peaks_path, args.out_bed)
    bgzip_and_tabix(args.out_bed, args.out_bed_gz, args.out_tbi)


if __name__ == "__main__":
    main()
