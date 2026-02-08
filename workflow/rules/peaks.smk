rule standardize_peaks:
    input:
        inferred=INFERRED_INPUTS
    output:
        bed=lambda wildcards: peaks_bed_path(wildcards.sample_id),
        bed_gz=lambda wildcards: peaks_bed_gz_path(wildcards.sample_id),
        tbi=lambda wildcards: peaks_tbi_path(wildcards.sample_id)
    params:
        sample_id=lambda wildcards: wildcards.sample_id,
        output_root=OUTPUT_ROOT
    shell:
        """
        python {REPO_ROOT}/workflow/scripts/bed/standardize_bed.py \
          --inferred {input.inferred} \
          --sample-id {params.sample_id} \
          --out-bed {output.bed} \
          --out-bed-gz {output.bed_gz} \
          --out-tbi {output.tbi}
        """
