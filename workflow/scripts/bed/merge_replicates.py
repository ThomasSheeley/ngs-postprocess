#!/usr/bin/env python3
import argparse
import gzip
import os
import shutil
import subprocess
import sys


def warn(message: str) -> None:
    print(f"WARN: {message}", file=sys.stderr)


def write_empty(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("")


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
    parser = argparse.ArgumentParser(description="Merge replicate BED files")
    parser.add_argument("--inputs", nargs="*", default=[])
    parser.add_argument("--out-gz", required=True)
    parser.add_argument("--out-tbi", required=True)
    parser.add_argument("--strategy", default="union")
    args = parser.parse_args()

    inputs = [p for p in args.inputs if p and os.path.exists(p)]
    tmp_bed = args.out_gz + ".tmp.bed"

    if not inputs:
        warn("No input BED files found; writing empty merged outputs")
        write_empty(tmp_bed)
        bgzip_and_tabix(tmp_bed, args.out_gz, args.out_tbi)
        os.remove(tmp_bed)
        return

    rows = []
    for path in inputs:
        with open(path, "r", encoding="utf-8") as handle:
            for line in handle:
                if not line.strip() or line.startswith("#"):
                    continue
                rows.append(line.rstrip("\n"))

    rows = sorted(set(rows))
    os.makedirs(os.path.dirname(args.out_gz), exist_ok=True)
    with open(tmp_bed, "w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(row + "\n")

    bgzip_and_tabix(tmp_bed, args.out_gz, args.out_tbi)
    os.remove(tmp_bed)


if __name__ == "__main__":
    main()
