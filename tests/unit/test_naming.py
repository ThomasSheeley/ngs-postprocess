
def test_sample_tag_format():
    sample_id = "sample_A"
    condition = "condition_A"
    replicate = "2"
    tag = f"{sample_id}__{condition}__rep{replicate}"
    assert tag == "sample_A__condition_A__rep2"
