import os

PEAKS_DIR = os.path.join(ARTIFACTS_DIR, "peaks")
BIGWIG_DIR = os.path.join(ARTIFACTS_DIR, "bigwig")
MERGED_DIR = os.path.join(ARTIFACTS_DIR, "peaks_merged")
HIC_DIR = os.path.join(ARTIFACTS_DIR, "hic")

for d in (PEAKS_DIR, BIGWIG_DIR, MERGED_DIR, HIC_DIR):
    os.makedirs(d, exist_ok=True)


def row_for_sample(sample_id):
    for row in rows:
        if (row.get("sample_id") or "").strip() == sample_id:
            return row
    return {}


def sample_tag(sample_id):
    row = row_for_sample(sample_id)
    condition = (row.get("condition") or "unknown").strip()
    replicate = (row.get("replicate") or "1").strip()
    return f"{sample_id}__{condition}__rep{replicate}"


def peaks_bed_path(sample_id):
    return os.path.join(PEAKS_DIR, f"{sample_tag(sample_id)}.bed")


def peaks_bed_gz_path(sample_id):
    return peaks_bed_path(sample_id) + ".gz"


def peaks_tbi_path(sample_id):
    return peaks_bed_gz_path(sample_id) + ".tbi"


def bigwig_path(sample_id):
    return os.path.join(BIGWIG_DIR, f"{sample_tag(sample_id)}.bw")


def merged_bed_gz_path(condition):
    return os.path.join(MERGED_DIR, f"{condition}.merged.bed.gz")


def merged_tbi_path(condition):
    return merged_bed_gz_path(condition) + ".tbi"


def condition_for_sample(sample_id):
    row = row_for_sample(sample_id)
    return (row.get("condition") or "unknown").strip()
