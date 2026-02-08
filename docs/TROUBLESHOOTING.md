# Troubleshooting

Common issues
- Missing `manifest.tsv`: ensure nfcore-runner completed and wrote results.
- Missing `run_manifest.json`: check `<run_dir>/logs/`.
- Permission errors on scratch: ensure `POSTPROCESS_SCRATCH` is writable.
- Empty outputs: the workflow is best-effort and will leave blank paths in the manifest when artifacts are missing.
