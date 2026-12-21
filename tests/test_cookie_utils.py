import json
import logging

from src.cookie_utils import is_dummy_cookie, load_cookies, warn_if_missing_fields


def test_load_cookies(tmp_path):
    fname = tmp_path / "cookies.json"
    fname.write_text(
        json.dumps({"steamLoginSecure": "token", "sessionid": "abc"}),
        encoding="utf8",
    )
    assert load_cookies(str(fname)) == {"steamLoginSecure": "token", "sessionid": "abc"}


def test_load_cookies_missing_file(tmp_path):
    assert load_cookies(str(tmp_path / "missing.json")) == {}


def test_warn_if_missing_fields(caplog):
    with caplog.at_level(logging.WARNING):
        warn_if_missing_fields({})
    assert "steamLoginSecure" in caplog.text


def test_warn_if_missing_fields_present(caplog):
    with caplog.at_level(logging.WARNING):
        warn_if_missing_fields({"steamLoginSecure": "token"})
    assert caplog.text == ""


def test_is_dummy_cookie():
    assert is_dummy_cookie(None)
    assert is_dummy_cookie({})
    assert not is_dummy_cookie({"steamLoginSecure": "token"})
