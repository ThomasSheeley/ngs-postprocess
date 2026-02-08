#!/usr/bin/env python3
import argparse
import csv
import json
import os
from datetime import datetime


def exists(path: str) -> str:
    return path if path and os.path.exists(path) else ""


def main() -> None:
    parser = argparse.ArgumentParser(description="Write ngs-postprocess output manifest")
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--output-root", required=True)
    parser.add_argument("--inferred", default="")
    parser.add_argument("--out", required=True)
    parser.add_argument("--provenance", required=True)
    args = parser.parse_args()

    output_root = os.path.abspath(args.output_root)
    inferred = args.inferred

    rows = []
    if inferred:
        with open(inferred, "r", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle, delimiter="\t")
            rows = [row for row in reader]

    def tag(row):
        sample_id = (row.get("sample_id") or "").strip()
        condition = (row.get("condition") or "unknown").strip()
        replicate = (row.get("replicate") or "1").strip()
        return f"{sample_id}__{condition}__rep{replicate}"

    out_rows = []
    for row in rows:
        sample_id = (row.get("sample_id") or "").strip()
        condition = (row.get("condition") or "unknown").strip()
        t = tag(row)

        standardized_peaks_bed = os.path.join(output_root, "artifacts", "peaks", f"{t}.bed")
        standardized_peaks_bed_gz = standardized_peaks_bed + ".gz"
        standardized_peaks_tbi = standardized_peaks_bed_gz + ".tbi"
        standardized_bigwig = os.path.join(output_root, "artifacts", "bigwig", f"{t}.bw")

        merged_bed_gz = os.path.join(output_root, "artifacts", "peaks_merged", f"{condition}.merged.bed.gz")
        merged_tbi = merged_bed_gz + ".tbi"

        fragment_qc_table = os.path.join(output_root, "qc", "fragment_qc.tsv")
        fragment_qc_summary = os.path.join(output_root, "qc", "fragment_qc_summary.tsv")

        hic_contact_map = os.path.join(output_root, "artifacts", "hic", f"{sample_id}.contact_map.txt")
        hic_qc_table = os.path.join(output_root, "qc", "hic_qc.tsv")
        hic_multiqc_report = os.path.join(output_root, "qc", "hic_multiqc_report.txt")

        postprocess_report = os.path.join(output_root, "manifests", "postprocess_report.md")

        out_rows.append({
            "run_id": (row.get("run_id") or "").strip(),
            "pipeline": (row.get("pipeline") or "").strip(),
            "organism": (row.get("organism") or "").strip(),
            "sample_id": sample_id,
            "replicate": (row.get("replicate") or "").strip(),
            "condition": condition,
            "standardized_bigwig": exists(standardized_bigwig),
            "standardized_peaks_bed": exists(standardized_peaks_bed),
            "standardized_peaks_bed_gz": exists(standardized_peaks_bed_gz),
            "standardized_peaks_tbi": exists(standardized_peaks_tbi),
            "merged_replicate_bed_gz": exists(merged_bed_gz),
            "merged_replicate_tbi": exists(merged_tbi),
            "fragment_qc_table": exists(fragment_qc_table),
            "fragment_qc_summary": exists(fragment_qc_summary),
            "hic_contact_map": exists(hic_contact_map),
            "hic_qc_table": exists(hic_qc_table),
            "hic_multiqc_report": exists(hic_multiqc_report),
            "postprocess_report": exists(postprocess_report),
            "provenance_json": exists(args.provenance),
        })

    fieldnames = [
        "run_id",
        "pipeline",
        "organism",
        "sample_id",
        "replicate",
        "condition",
        "standardized_bigwig",
        "standardized_peaks_bed",
        "standardized_peaks_bed_gz",
        "standardized_peaks_tbi",
        "merged_replicate_bed_gz",
        "merged_replicate_tbi",
        "fragment_qc_table",
        "fragment_qc_summary",
        "hic_contact_map",
        "hic_qc_table",
        "hic_multiqc_report",
        "postprocess_report",
        "provenance_json",
    ]

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        for row in out_rows:
            writer.writerow({k: row.get(k, "") for k in fieldnames})

    provenance = {
        "timestamp": datetime.now().isoformat(),
        "run_dir": os.path.abspath(args.run_dir),
        "output_root": output_root,
        "inferred_inputs": os.path.abspath(inferred) if inferred else "",
    }
    os.makedirs(os.path.dirname(args.provenance), exist_ok=True)
    with open(args.provenance, "w", encoding="utf-8") as handle:
        json.dump(provenance, handle, indent=2, sort_keys=True)


if __name__ == "__main__":
    main()
