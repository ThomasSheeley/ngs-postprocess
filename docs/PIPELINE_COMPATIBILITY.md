# Pipeline Compatibility

This repository consumes `manifest.tsv` from nfcore-runner and augments it with best-effort scanning under `<run_dir>/results/`.

Expected artifacts by pipeline
- cutandrun/chipseq/atacseq: peaks, bigWigs, optional BAMs
- rnaseq: counts, bigWigs, optional BAMs
- hic: .hic/.cool contact maps, multiqc report

Scanning rules are defined in `configs/defaults/pipelines/<pipeline>.yaml`.
