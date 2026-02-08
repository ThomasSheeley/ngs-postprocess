rule infer_inputs:
    input:
        manifest=INPUT_MANIFEST,
        run_manifest=RUN_MANIFEST,
        pipeline_config=PIPELINE_CONFIG,
    output:
        INFERRED_INPUTS
    shell:
        """
        python {REPO_ROOT}/workflow/scripts/manifest/infer_outputs.py \
          --input-manifest {input.manifest} \
          --run-dir {RUN_DIR} \
          --pipeline-config {input.pipeline_config} \
          --out {output}
        """

rule write_output_manifest:
    input:
        inferred=INFERRED_INPUTS
    output:
        manifest=OUTPUT_MANIFEST,
        provenance=PROVENANCE_JSON
    shell:
        """
        python {REPO_ROOT}/workflow/scripts/manifest/write_output_manifest.py \
          --run-dir {RUN_DIR} \
          --output-root {OUTPUT_ROOT} \
          --inferred {input.inferred} \
          --out {output.manifest} \
          --provenance {output.provenance}
        """
