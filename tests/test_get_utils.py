import src.get_utils as get_utils


def make_mocks(monkeypatch, cached, fetched, stale):
    calls = {"fetch": 0, "save": 0, "save_ts": 0}
    monkeypatch.setattr(get_utils, "load_free_licenses", lambda: list(cached))
    monkeypatch.setattr(get_utils, "is_free_licenses_cache_stale", lambda: stale)

    def fake_fetch():
        calls["fetch"] += 1
        return list(fetched)

    def fake_save(ids):
        calls["save"] += 1

    def fake_save_ts():
        calls["save_ts"] += 1

    monkeypatch.setattr(get_utils, "fetch_free_licenses", fake_fetch)
    monkeypatch.setattr(get_utils, "save_free_licenses", fake_save)
    monkeypatch.setattr(get_utils, "save_free_licenses_timestamp", fake_save_ts)
    return calls


def test_get_free_ids_uses_fresh_cache(monkeypatch):
    calls = make_mocks(monkeypatch, cached=[1, 2], fetched=[9], stale=False)
    assert get_utils.get_free_ids() == [1, 2]
    assert calls == {"fetch": 0, "save": 0, "save_ts": 0}


def test_get_free_ids_refreshes_stale_cache(monkeypatch):
    calls = make_mocks(monkeypatch, cached=[1, 2], fetched=[3, 4], stale=True)
    assert get_utils.get_free_ids() == [3, 4]
    assert calls["fetch"] == 1
    assert calls["save"] == 1
    assert calls["save_ts"] == 1


def test_get_free_ids_fetches_when_cache_empty(monkeypatch):
    calls = make_mocks(monkeypatch, cached=[], fetched=[5], stale=False)
    assert get_utils.get_free_ids() == [5]
    assert calls["fetch"] == 1


def test_get_free_ids_force_update(monkeypatch):
    calls = make_mocks(monkeypatch, cached=[1], fetched=[7], stale=False)
    assert get_utils.get_free_ids(force_update=True) == [7]
    assert calls["fetch"] == 1


def test_get_free_ids_does_not_save_empty_fetch(monkeypatch):
    calls = make_mocks(monkeypatch, cached=[], fetched=[], stale=False)
    assert get_utils.get_free_ids() == []
    assert calls["fetch"] == 1
    assert calls["save"] == 0
    assert calls["save_ts"] == 0
