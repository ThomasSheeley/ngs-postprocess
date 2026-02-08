**Standardized Naming Conventions**

Artifacts are written under `<run_dir>/results/postprocess/`.

Per-sample files
`artifacts/peaks/{sample_id}__{condition}__rep{replicate}.bed`
`artifacts/bigwig/{sample_id}__{condition}__rep{replicate}.bw`

Merged replicates
`artifacts/peaks_merged/{condition}.merged.bed.gz`

QC tables
`qc/fragment_qc.tsv`
`qc/fragment_qc_summary.tsv`

Manifests
`manifests/output_manifest.tsv`
`manifests/provenance.json`
