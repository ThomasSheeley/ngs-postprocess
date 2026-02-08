import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def test_validate_run_manifest_ok():
    fixture = Path(__file__).resolve().parents[1] / "fixtures" / "example_run_dir"
    with tempfile.TemporaryDirectory() as tmpdir:
        work = Path(tmpdir) / "run"
        shutil.copytree(fixture, work)
        results_dir = work / "results"
        results_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(work / "results_manifest.tsv", results_dir / "manifest.tsv")

        script = Path(__file__).resolve().parents[2] / "bin" / "validate_run_manifest.py"
        result = subprocess.run([sys.executable, str(script), "--run-dir", str(work)])
        assert result.returncode == 0
