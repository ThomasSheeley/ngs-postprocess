#!/usr/bin/env python3
import argparse
import os
import sys


def die(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def top_level_keys(path: str) -> set:
    keys = set()
    try:
        with open(path, "r", encoding="utf-8") as handle:
            for line in handle:
                stripped = line.strip()
                if not stripped or stripped.startswith("#"):
                    continue
                if stripped.startswith("-"):
                    continue
                if line.startswith(" ") or line.startswith("\t"):
                    continue
                if ":" in line:
                    key = line.split(":", 1)[0].strip()
                    if key:
                        keys.add(key)
    except FileNotFoundError:
        die(f"Config file not found: {path}")
    return keys


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate ngs-postprocess config YAML")
    parser.add_argument("--config", required=True)
    args = parser.parse_args()

    if not os.path.exists(args.config):
        die(f"Config file not found: {args.config}")

    keys = top_level_keys(args.config)

    required = {"run_dir", "pipeline", "merge_strategy"}
    missing = required.difference(keys)
    if missing:
        die(f"Config missing required keys: {', '.join(sorted(missing))}")

    if "organism" not in keys and "build" not in keys:
        die("Config must include 'organism' or 'build'")

    if "canonical_chroms" not in keys and "canonical_chrom" not in keys:
        die("Config must include canonical chrom settings (canonical_chroms or canonical_chrom)")

    print("Postprocess config validation OK.")


if __name__ == "__main__":
    main()
