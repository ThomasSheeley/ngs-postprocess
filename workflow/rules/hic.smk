rule hic_outputs:
    input:
        inferred=INFERRED_INPUTS
    output:
        qc=os.path.join(QC_DIR, "hic_qc.tsv"),
        multiqc=os.path.join(QC_DIR, "hic_multiqc_report.txt"),
        sentinel=os.path.join(HIC_DIR, "contacts.done")
    shell:
        """
        python {REPO_ROOT}/workflow/scripts/hic/parse_hic_outputs.py \
          --run-dir {RUN_DIR} \
          --inferred {input.inferred} \
          --contacts-dir {HIC_DIR} \
          --out-qc {output.qc} \
          --out-multiqc {output.multiqc} \
          --sentinel {output.sentinel}
        """
