#!/usr/bin/env python3
import argparse
import csv
import os


def find_multiqc(results_dir: str) -> str:
    for root, _, files in os.walk(results_dir):
        for name in files:
            lower = name.lower()
            if "multiqc" in lower and lower.endswith(".html"):
                return os.path.join(root, name)
    return ""


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse Hi-C outputs (best-effort)")
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--inferred", required=True)
    parser.add_argument("--contacts-dir", required=True)
    parser.add_argument("--out-qc", required=True)
    parser.add_argument("--out-multiqc", required=True)
    parser.add_argument("--sentinel", required=True)
    args = parser.parse_args()

    os.makedirs(args.contacts_dir, exist_ok=True)

    qc_rows = []
    with open(args.inferred, "r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        for row in reader:
            sample_id = (row.get("sample_id") or "").strip()
            hic_path = (row.get("hic") or "").strip()
            contact_path = os.path.join(args.contacts_dir, f"{sample_id}.contact_map.txt")
            with open(contact_path, "w", encoding="utf-8") as out_handle:
                out_handle.write(hic_path)
            qc_rows.append({
                "sample_id": sample_id,
                "hic_contact_map": hic_path
            })

    os.makedirs(os.path.dirname(args.out_qc), exist_ok=True)
    with open(args.out_qc, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["sample_id", "hic_contact_map"], delimiter="\t")
        writer.writeheader()
        for row in qc_rows:
            writer.writerow(row)

    results_dir = os.path.join(args.run_dir, "results")
    multiqc = find_multiqc(results_dir)
    os.makedirs(os.path.dirname(args.out_multiqc), exist_ok=True)
    with open(args.out_multiqc, "w", encoding="utf-8") as handle:
        handle.write(multiqc)

    with open(args.sentinel, "w", encoding="utf-8") as handle:
        handle.write("ok")


if __name__ == "__main__":
    main()
