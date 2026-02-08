#!/usr/bin/env python3
import argparse
import hashlib
import os
import shutil
import sys
import csv


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def copy_tree(src: str, dest: str) -> None:
    if not os.path.exists(src):
        return
    for root, dirs, files in os.walk(src):
        rel = os.path.relpath(root, src)
        target_root = os.path.join(dest, rel)
        os.makedirs(target_root, exist_ok=True)
        for name in files:
            shutil.copy2(os.path.join(root, name), os.path.join(target_root, name))


def main() -> None:
    parser = argparse.ArgumentParser(description="Publish outputs and write checksums")
    parser.add_argument("--output-root", required=True)
    parser.add_argument("--output-manifest", required=True)
    parser.add_argument("--publish-root", required=True)
    parser.add_argument("--done", required=True)
    args = parser.parse_args()

    if not args.publish_root:
        os.makedirs(os.path.dirname(args.done), exist_ok=True)
        with open(args.done, "w", encoding="utf-8") as handle:
            handle.write("publish disabled")
        return

    output_root = os.path.abspath(args.output_root)
    publish_root = os.path.abspath(args.publish_root)

    os.makedirs(publish_root, exist_ok=True)
    copy_tree(os.path.join(output_root, "artifacts"), os.path.join(publish_root, "artifacts"))
    copy_tree(os.path.join(output_root, "qc"), os.path.join(publish_root, "qc"))
    copy_tree(os.path.join(output_root, "manifests"), os.path.join(publish_root, "manifests"))

    # Write a lightweight README in publish_root
    samples = 0
    with_peaks = 0
    with_bigwig = 0
    if os.path.exists(args.output_manifest):
        with open(args.output_manifest, "r", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle, delimiter="\t")
            for row in reader:
                samples += 1
                if (row.get("standardized_peaks_bed_gz") or "").strip():
                    with_peaks += 1
                if (row.get("standardized_bigwig") or "").strip():
                    with_bigwig += 1

    readme_path = os.path.join(publish_root, "README.md")
    with open(readme_path, "w", encoding="utf-8") as handle:
        handle.write("# ngs-postprocess published dataset\n\n")
        handle.write(f"Samples: {samples}\n\n")
        handle.write(f"Samples with standardized peaks: {with_peaks}\n\n")
        handle.write(f"Samples with standardized bigWig: {with_bigwig}\n\n")
        handle.write("This dataset was produced by ngs-postprocess.\n")

    checksums_path = os.path.join(publish_root, "checksums.tsv")
    with open(checksums_path, "w", encoding="utf-8") as handle:
        handle.write("path\tsha256\n")
        for root, _, files in os.walk(publish_root):
            for name in files:
                if name == "checksums.tsv":
                    continue
                path = os.path.join(root, name)
                rel = os.path.relpath(path, publish_root)
                handle.write(f"{rel}\t{sha256_file(path)}\n")

    os.makedirs(os.path.dirname(args.done), exist_ok=True)
    with open(args.done, "w", encoding="utf-8") as handle:
        handle.write("published")


if __name__ == "__main__":
    main()
