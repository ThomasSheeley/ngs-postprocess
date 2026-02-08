# ngs-postprocess

Snakemake-based post-processing and curation layer for outputs produced by `nfcore-runner`. This repository does **not** run Nextflow or nf-core pipelines. It only consumes an existing `run_dir` and produces standardized downstream artifacts plus a postprocess output manifest.

**What this does**
- Reads `run_dir/results/manifest.tsv` and `run_dir/logs/run_manifest.json`.
- Standardizes peak calls, bigWigs, fragment QC summaries, and Hi-C outputs (best-effort).
- Writes a new output manifest that records standardized artifacts and provenance.

**Required Inputs**
Your `run_dir` must look like:
`<run_dir>/inputs/`
`<run_dir>/results/`
`<run_dir>/logs/`

And must contain:
- `<run_dir>/logs/run_manifest.json`
- `<run_dir>/results/manifest.tsv`

**Scratch / Work Directory**
Large intermediates and Snakemake state go to a configurable scratch location. Set:
`POSTPROCESS_SCRATCH=/path/to/scratch`

If not set, the workflow uses:
`<run_dir>/results/postprocess/work`

You can also set `scratch:` in your run config file to override the work directory.

**Output Structure**
Default output root:
`<run_dir>/results/postprocess/`

Subfolders:
- `artifacts/` standardized files
- `qc/` QC tables and summaries
- `manifests/` output manifest and metadata
- `logs/`

**Run Examples**

Local:
`bin/postprocess_run.sh --run-dir <run_dir> --pipeline cutandrun --organism human_hg38 --profile local`

SLURM:
`bin/postprocess_run.sh --run-dir <run_dir> --pipeline chipseq --organism human_hg38 --profile slurm`

**Best-Effort Outputs**
If an artifact is missing, the workflow does not fail. The output manifest will include empty strings for missing paths.

**Extending**
To add a new method, copy the template in `templates/new_rule_method/` and follow `docs/EXTENDING.md`.
