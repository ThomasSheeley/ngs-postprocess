# Example rule extension template
# Copy into workflow/rules/ and edit

rule method_template:
    input:
        manifest=OUTPUT_MANIFEST
    output:
        marker=os.path.join(ARTIFACTS_DIR, "method_template", "method.done")
    shell:
        """
        python {REPO_ROOT}/templates/new_rule_method/scripts/method_template/run_method.py \
          --output {output.marker}
        """
