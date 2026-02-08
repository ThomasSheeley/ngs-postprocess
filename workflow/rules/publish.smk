rule publish_outputs:
    input:
        manifest=OUTPUT_MANIFEST
    output:
        done=os.path.join(LOGS_DIR, "publish.done")
    params:
        publish_root=lambda wildcards: config.get("publish_root", "")
    shell:
        """
        python {REPO_ROOT}/workflow/scripts/publish/write_checksums.py \
          --output-root {OUTPUT_ROOT} \
          --output-manifest {input.manifest} \
          --publish-root {params.publish_root} \
          --done {output.done}
        """
