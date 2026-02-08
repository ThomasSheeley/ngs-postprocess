rule merge_replicates:
    input:
        beds=lambda wildcards: [peaks_bed_path(s) for s in condition_map.get(wildcards.condition, [])]
    output:
        gz=lambda wildcards: merged_bed_gz_path(wildcards.condition),
        tbi=lambda wildcards: merged_tbi_path(wildcards.condition)
    params:
        condition=lambda wildcards: wildcards.condition,
        merge_strategy=lambda wildcards: config.get("merge_strategy", "union")
    shell:
        """
        python {REPO_ROOT}/workflow/scripts/bed/merge_replicates.py \
          --inputs {input.beds} \
          --out-gz {output.gz} \
          --out-tbi {output.tbi} \
          --strategy {params.merge_strategy}
        """
