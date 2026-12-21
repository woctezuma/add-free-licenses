import logging

import add_free_licenses as app


def make_mocks(monkeypatch, free_ids, owned_ids):
    monkeypatch.setattr(app, "get_free_ids", lambda: list(free_ids))
    monkeypatch.setattr(app, "get_owned_ids", lambda **kwargs: list(owned_ids))
    monkeypatch.setattr(app, "load_cookies", lambda: {})


def test_dry_run_skips_activation(monkeypatch, caplog):
    make_mocks(monkeypatch, free_ids=[1, 2, 3], owned_ids=[2])
    calls = {"batch": 0, "save": 0}

    def fake_batch(ids):
        calls["batch"] += 1
        return []

    def fake_save(ids):
        calls["save"] += 1

    monkeypatch.setattr(app, "batch_process", fake_batch)
    monkeypatch.setattr(app, "save_activated_licenses", fake_save)

    with caplog.at_level(logging.INFO):
        app.main(dry_run=True)

    assert calls == {"batch": 0, "save": 0}
    assert "Dry run" in caplog.text


def test_main_activates_new_ids(monkeypatch):
    make_mocks(monkeypatch, free_ids=[1, 2, 3], owned_ids=[2])
    monkeypatch.setattr(app, "is_rate_limited", lambda: False)
    monkeypatch.setattr(app, "batch_process", lambda ids: sorted(ids))
    saved = []
    monkeypatch.setattr(app, "save_activated_licenses", lambda ids: saved.append(ids))

    app.main()

    assert saved == [[2, 1, 3]]


def test_main_warns_about_free_packages(monkeypatch, caplog):
    make_mocks(monkeypatch, free_ids=[], owned_ids=[])

    with caplog.at_level(logging.WARNING):
        app.main(dry_run=True)

    assert "FreePackages" in caplog.text


def test_parse_args_dry_run():
    assert app.parse_args([]).dry_run is False
    assert app.parse_args(["--dry-run"]).dry_run is True
