#!/usr/bin/env python3
import argparse
import os
import subprocess
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description="Write ngs-postprocess output manifest")
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--output-root", default="")
    parser.add_argument("--out", default="")
    args = parser.parse_args()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.abspath(os.path.join(script_dir, ".."))
    run_dir = os.path.abspath(args.run_dir)

    output_root = args.output_root or os.path.join(run_dir, "results", "postprocess")
    out_path = args.out or os.path.join(output_root, "manifests", "output_manifest.tsv")

    script = os.path.join(repo_root, "workflow", "scripts", "manifest", "write_output_manifest.py")

    cmd = [
        sys.executable,
        script,
        "--run-dir",
        run_dir,
        "--output-root",
        output_root,
        "--out",
        out_path,
    ]

    result = subprocess.run(cmd)
    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
