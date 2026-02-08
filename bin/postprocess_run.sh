#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: bin/postprocess_run.sh --run-dir <path> [--pipeline <name>] [--organism <id>] [--profile <local|slurm>] [--config <yaml>] [--publish] [-- <extra snakemake args>]
USAGE
}

die() {
  echo "ERROR: $*" >&2
  exit 1
}

run_dir=""
pipeline=""
organism=""
profile="local"
config_file=""
publish=0
extra_args=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --run-dir)
      run_dir="${2:-}"
      shift 2
      ;;
    --pipeline)
      pipeline="${2:-}"
      shift 2
      ;;
    --organism)
      organism="${2:-}"
      shift 2
      ;;
    --profile)
      profile="${2:-}"
      shift 2
      ;;
    --config)
      config_file="${2:-}"
      shift 2
      ;;
    --publish)
      publish=1
      shift
      ;;
    --)
      shift
      extra_args=("$@")
      break
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      die "Unknown argument: $1"
      ;;
  esac
done

if [[ -z "$run_dir" ]]; then
  usage
  die "--run-dir is required"
fi

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/.." && pwd)"

python3 "$repo_root/bin/validate_run_manifest.py" --run-dir "$run_dir"

if [[ -z "$pipeline" ]]; then
  pipeline=$(python3 - <<'PY'
import json
import os
import sys
path = os.path.join(sys.argv[1], "logs", "run_manifest.json")
with open(path, "r", encoding="utf-8") as handle:
    data = json.load(handle)
p = data.get("pipeline", "")
if "/" in p:
    p = p.split("/")[-1]
print(p)
PY
"$run_dir")
fi

if [[ -z "$pipeline" ]]; then
  die "Could not infer pipeline from run_manifest.json. Provide --pipeline."
fi

if [[ -z "$organism" ]]; then
  organism="unknown"
fi

if [[ -z "$config_file" ]]; then
  config_file="$run_dir/logs/postprocess.config.yaml"
  if [[ ! -f "$config_file" ]]; then
    template="$repo_root/templates/run_config_template.yaml"
    cp "$template" "$config_file"
    python3 - <<'PY'
import os
import sys
path = sys.argv[1]
run_dir = sys.argv[2]
pipeline = sys.argv[3]
organism = sys.argv[4]
with open(path, "r", encoding="utf-8") as handle:
    content = handle.read()
content = content.replace("__RUN_DIR__", run_dir)
content = content.replace("__PIPELINE__", pipeline)
content = content.replace("__ORGANISM__", organism)
with open(path, "w", encoding="utf-8") as handle:
    handle.write(content)
PY
"$config_file" "$run_dir" "$pipeline" "$organism"
    echo "Wrote default config: $config_file"
  fi
fi

python3 "$repo_root/bin/validate_postprocess_config.py" --config "$config_file"

output_root=$(python3 - <<'PY'
import sys
path = sys.argv[1]
value = ""
with open(path, "r", encoding="utf-8") as handle:
    for line in handle:
        if line.strip().startswith("output_root:"):
            value = line.split(":", 1)[1].strip().strip('"')
            break
print(value)
PY
"$config_file")

if [[ -z "$output_root" ]]; then
  output_root="$run_dir/results/postprocess"
fi

scratch_cfg=$(python3 - <<'PY'
import sys
path = sys.argv[1]
value = ""
with open(path, "r", encoding="utf-8") as handle:
    for line in handle:
        if line.strip().startswith("scratch:"):
            value = line.split(":", 1)[1].strip().strip('"')
            break
print(value)
PY
"$config_file")

if [[ -n "${POSTPROCESS_SCRATCH:-}" ]]; then
  workdir="$POSTPROCESS_SCRATCH"
elif [[ -n "$scratch_cfg" ]]; then
  workdir="$scratch_cfg"
else
  workdir="$output_root/work"
fi
mkdir -p "$workdir"

profile_path="$repo_root/configs/profiles/$profile"
if [[ ! -d "$profile_path" ]]; then
  die "Profile not found: $profile_path"
fi

snakemake_cmd=(
  snakemake
  --snakefile "$repo_root/workflow/Snakefile"
  --directory "$workdir"
  --profile "$profile_path"
  --configfile "$config_file"
  --config
    run_dir="$run_dir"
    pipeline="$pipeline"
    organism="$organism"
    output_root="$output_root"
    scratch="$workdir"
    publish="$publish"
)

if [[ ${#extra_args[@]} -gt 0 ]]; then
  snakemake_cmd+=("${extra_args[@]}")
fi

"${snakemake_cmd[@]}"
