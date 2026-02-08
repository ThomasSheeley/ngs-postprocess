rule fragment_qc_table:
    input:
        inferred=INFERRED_INPUTS
    output:
        table=os.path.join(QC_DIR, "fragment_qc.tsv")
    shell:
        """
        python {REPO_ROOT}/workflow/scripts/qc/parse_fragment_qc.py \
          --run-dir {RUN_DIR} \
          --inferred {input.inferred} \
          --out {output.table}
        """

rule fragment_qc_summary:
    input:
        table=os.path.join(QC_DIR, "fragment_qc.tsv")
    output:
        summary=os.path.join(QC_DIR, "fragment_qc_summary.tsv")
    shell:
        """
        python {REPO_ROOT}/workflow/scripts/qc/summarize_qc.py \
          --table {input.table} \
          --out {output.summary}
        """
