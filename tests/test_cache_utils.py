from src.cache_utils import (
    load_activated_licenses,
    load_free_licenses,
    save_activated_licenses,
    save_free_licenses,
)


def test_activated_licenses_roundtrip_sorted(tmp_path):
    fname = str(tmp_path / "activated.json")
    save_activated_licenses([10, 2, 1], fname)
    assert load_activated_licenses(fname) == [1, 2, 10]


def test_free_licenses_roundtrip_sorted(tmp_path):
    fname = str(tmp_path / "free.json")
    save_free_licenses([30, 4], fname)
    assert load_free_licenses(fname) == [4, 30]


def test_load_missing_file_returns_empty(tmp_path):
    assert load_activated_licenses(str(tmp_path / "missing.json")) == []
    assert load_free_licenses(str(tmp_path / "missing.json")) == []
