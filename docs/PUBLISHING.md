# Publishing

Publishing copies standardized outputs into a user-defined `publish_root` and writes checksums.

Steps
1. Set `publish: true` and `publish_root: /path/to/publish_root` in your config.
2. Run the workflow.
3. Check `publish_root/artifacts`, `publish_root/qc`, and `publish_root/manifests`.

Use a dry-run first if you are unsure about permissions or paths.
