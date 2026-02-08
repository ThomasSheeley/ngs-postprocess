rule postprocess_report:
    input:
        manifest=OUTPUT_MANIFEST
    output:
        report=REPORT_MD
    shell:
        """
        python {REPO_ROOT}/workflow/scripts/publish/make_dataset_readme.py \
          --output-manifest {input.manifest} \
          --out {output.report}
        """
