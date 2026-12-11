from src.json_utils import safe_load_json, safe_save_json


def test_safe_load_json_missing_file(tmp_path):
    assert safe_load_json(str(tmp_path / "missing.json")) == []


def test_safe_save_and_load_roundtrip(tmp_path):
    fname = str(tmp_path / "data.json")
    safe_save_json([3, 1, 2], fname)
    assert safe_load_json(fname) == [3, 1, 2]
