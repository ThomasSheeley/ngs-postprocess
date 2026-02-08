rule standardize_bigwig:
    input:
        inferred=INFERRED_INPUTS
    output:
        bw=lambda wildcards: bigwig_path(wildcards.sample_id)
    params:
        sample_id=lambda wildcards: wildcards.sample_id
    shell:
        """
        python {REPO_ROOT}/workflow/scripts/bigwig/validate_bigwig.py \
          --inferred {input.inferred} \
          --sample-id {params.sample_id} \
          --out-bw {output.bw}
        """
