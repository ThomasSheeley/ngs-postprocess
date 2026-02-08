# Extending ngs-postprocess

1. Copy `templates/new_rule_method/` to a new folder name.
2. Rename `method_template` to your method name in rules and scripts.
3. Update `schemas/method_template.columns.tsv` with new manifest columns.
4. Add your new rule file to `workflow/Snakefile`.
5. Update documentation as needed.
