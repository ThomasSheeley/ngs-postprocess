#!/usr/bin/env python3
import argparse
import json
import os
import sys
from datetime import datetime


def die(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description="Register a postprocess dataset")
    parser.add_argument("--output-root", required=True)
    parser.add_argument("--dataset-id", required=True)
    parser.add_argument("--description", default="")
    args = parser.parse_args()

    output_root = os.path.abspath(args.output_root)
    manifests_dir = os.path.join(output_root, "manifests")
    os.makedirs(manifests_dir, exist_ok=True)

    payload = {
        "dataset_id": args.dataset_id,
        "description": args.description,
        "timestamp": datetime.now().isoformat(),
        "output_root": output_root,
    }

    out_path = os.path.join(manifests_dir, "dataset.json")
    try:
        with open(out_path, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, sort_keys=True)
    except Exception as exc:
        die(f"Failed to write {out_path}: {exc}")

    print(f"Wrote dataset registration: {out_path}")


if __name__ == "__main__":
    main()
