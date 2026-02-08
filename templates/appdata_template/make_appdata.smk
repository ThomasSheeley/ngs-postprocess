# Placeholder Snakemake file for appdata generation
rule appdata_bundle:
    output:
        marker="appdata_bundle.done"
    shell:
        """
        echo "appdata bundle placeholder" > {output.marker}
        """
