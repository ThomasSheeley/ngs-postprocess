#!/usr/bin/env python3
import argparse
import os


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse method outputs")
    parser.add_argument("--input", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write("parsed outputs placeholder")


if __name__ == "__main__":
    main()
