#!/usr/bin/env python3
import argparse
import csv
import os
import sys
from typing import List

import yaml


def list_files(root: str) -> List[str]:
    paths: List[str] = []
    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            paths.append(os.path.join(dirpath, name))
    return sorted(paths)


def find_first(files: List[str], sample_id: str, exts: List[str], name_contains: List[str]) -> str:
    sid = (sample_id or "").lower()
    exts = tuple(e.lower() for e in exts)
    tokens = [t.lower() for t in name_contains if t]
    for path in files:
        base = os.path.basename(path).lower()
        if sid and sid not in base:
            continue
        if exts and not base.endswith(exts):
            continue
        if tokens and not any(t in base for t in tokens):
            continue
        return path
    return ""


def find_multiqc(files: List[str]) -> str:
    for path in files:
        base = os.path.basename(path).lower()
        if "multiqc" in base and base.endswith(".html"):
            return path
    return ""


def main() -> None:
    parser = argparse.ArgumentParser(description="Infer missing outputs from nfcore-runner manifest")
    parser.add_argument("--input-manifest", required=True)
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--pipeline-config", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    with open(args.pipeline_config, "r", encoding="utf-8") as handle:
        pipeline_cfg = yaml.safe_load(handle) or {}

    results_dir = os.path.join(args.run_dir, "results")
    files = list_files(results_dir)
    multiqc_report = find_multiqc(files)

    with open(args.input_manifest, "r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        rows = []
        for row in reader:
            sample_id = (row.get("sample_id") or "").strip()
            if not sample_id:
                continue

            peaks = (row.get("peaks") or "").strip()
            if not peaks:
                peaks = find_first(
                    files,
                    sample_id,
                    pipeline_cfg.get("peak_extensions", []),
                    pipeline_cfg.get("name_contains", {}).get("peaks", []),
                )

            bigwig = (row.get("bigwig") or "").strip()
            if not bigwig:
                bigwig = find_first(
                    files,
                    sample_id,
                    pipeline_cfg.get("bigwig_extensions", []),
                    pipeline_cfg.get("name_contains", {}).get("bigwig", []),
                )

            bam = (row.get("bam") or "").strip()
            if not bam:
                bam = find_first(
                    files,
                    sample_id,
                    pipeline_cfg.get("bam_extensions", []),
                    pipeline_cfg.get("name_contains", {}).get("bam", []),
                )

            counts = (row.get("counts") or "").strip()
            if not counts:
                counts = find_first(
                    files,
                    sample_id,
                    pipeline_cfg.get("counts_extensions", []),
                    pipeline_cfg.get("name_contains", {}).get("counts", []),
                )

            hic = ""
            if pipeline_cfg.get("hic_extensions"):
                hic = find_first(
                    files,
                    sample_id,
                    pipeline_cfg.get("hic_extensions", []),
                    pipeline_cfg.get("name_contains", {}).get("hic", []),
                )

            out_row = {
                "run_id": (row.get("run_id") or "").strip(),
                "pipeline": (row.get("pipeline") or "").strip(),
                "organism": (row.get("organism") or "").strip(),
                "sample_id": sample_id,
                "replicate": (row.get("replicate") or "").strip(),
                "condition": (row.get("condition") or "").strip(),
                "fastq_1": (row.get("fastq_1") or "").strip(),
                "fastq_2": (row.get("fastq_2") or "").strip(),
                "bam": bam,
                "bai": (row.get("bai") or "").strip(),
                "bigwig": bigwig,
                "peaks": peaks,
                "counts": counts,
                "qc_report": (row.get("qc_report") or "").strip(),
                "multiqc_report": (row.get("multiqc_report") or "").strip() or multiqc_report,
                "hic": hic,
            }
            rows.append(out_row)

    fieldnames = [
        "run_id",
        "pipeline",
        "organism",
        "sample_id",
        "replicate",
        "condition",
        "fastq_1",
        "fastq_2",
        "bam",
        "bai",
        "bigwig",
        "peaks",
        "counts",
        "qc_report",
        "multiqc_report",
        "hic",
    ]

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


if __name__ == "__main__":
    main()
