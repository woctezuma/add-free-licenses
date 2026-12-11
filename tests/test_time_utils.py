import src.time_utils as time_utils


def test_get_wait_time(monkeypatch):
    monkeypatch.setattr(time_utils, "get_timestamp", lambda: 1000.0)
    assert time_utils.get_wait_time(1000.0) == time_utils.RATE_LIMIT_COOLDOWN_IN_SECONDS
    assert time_utils.get_wait_time(0.0) == 2600


def test_is_rate_limited(monkeypatch):
    monkeypatch.setattr(time_utils, "get_timestamp", lambda: 1000.0)
    assert time_utils.is_rate_limited(1000.0)
    assert not time_utils.is_rate_limited(1000.0 - 3600)


def test_free_licenses_cache_staleness(monkeypatch):
    monkeypatch.setattr(time_utils, "get_timestamp", lambda: 1000.0)
    ttl = time_utils.FREE_LICENSES_CACHE_TTL_IN_SECONDS
    assert not time_utils.is_free_licenses_cache_stale(1000.0)
    assert time_utils.is_free_licenses_cache_stale(1000.0 - ttl)


def test_timestamp_roundtrip(tmp_path):
    fname = str(tmp_path / "ts.json")
    assert time_utils.load_timestamp(fname) == 0
    time_utils.save_timestamp(123.5, fname)
    assert time_utils.load_timestamp(fname) == 123.5
