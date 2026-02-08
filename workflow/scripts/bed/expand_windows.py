#!/usr/bin/env python3
import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Expand BED windows by a fixed size")
    parser.add_argument("--in-bed", required=True)
    parser.add_argument("--out-bed", required=True)
    parser.add_argument("--window", type=int, default=0)
    args = parser.parse_args()

    with open(args.in_bed, "r", encoding="utf-8") as src, open(args.out_bed, "w", encoding="utf-8") as dest:
        for line in src:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 3:
                continue
            start = max(0, int(parts[1]) - args.window)
            end = int(parts[2]) + args.window
            parts[1] = str(start)
            parts[2] = str(end)
            dest.write("\t".join(parts) + "\n")


if __name__ == "__main__":
    main()
