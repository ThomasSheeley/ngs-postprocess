#!/usr/bin/env python3
import argparse
import csv
import json
import os
import sys


def die(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate nfcore-runner run_dir inputs")
    parser.add_argument("--run-dir", required=True)
    args = parser.parse_args()

    run_dir = os.path.abspath(args.run_dir)

    for sub in ("inputs", "results", "logs"):
        path = os.path.join(run_dir, sub)
        if not os.path.isdir(path):
            die(f"Missing required directory: {path}")

    run_manifest = os.path.join(run_dir, "logs", "run_manifest.json")
    if not os.path.exists(run_manifest):
        die(f"Missing run_manifest.json: {run_manifest}")

    try:
        with open(run_manifest, "r", encoding="utf-8") as handle:
            json.load(handle)
    except Exception as exc:
        die(f"run_manifest.json is not valid JSON: {exc}")

    manifest_path = os.path.join(run_dir, "results", "manifest.tsv")
    if not os.path.exists(manifest_path):
        die(f"Missing manifest.tsv: {manifest_path}")

    required = {"run_id", "pipeline", "sample_id"}
    with open(manifest_path, "r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if not reader.fieldnames:
            die("manifest.tsv has no header")
        missing = required.difference(reader.fieldnames)
        if missing:
            die(f"manifest.tsv missing required columns: {', '.join(sorted(missing))}")

    print("Run directory validation OK.")


if __name__ == "__main__":
    main()
