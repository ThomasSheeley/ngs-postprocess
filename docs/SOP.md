# SOP

1. Run nfcore-runner to produce a `run_dir` with `results/manifest.tsv` and `logs/run_manifest.json`.
2. Create or edit a postprocess config from `templates/run_config_template.yaml`.
3. Run:
   `bin/postprocess_run.sh --run-dir <run_dir> --pipeline <pipeline> --organism <organism> --profile <local|slurm>`
4. Review outputs under `<run_dir>/results/postprocess/`.
5. Optional: enable publishing by setting `publish: true` and `publish_root` in the config.
