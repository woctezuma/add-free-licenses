import src.fetch_utils as fetch_utils


class FakeResponse:
    def __init__(self, ok=True, text="", payload=None):
        self.ok = ok
        self.text = text
        self._payload = payload

    def json(self):
        return self._payload


def mock_get(monkeypatch, response):
    monkeypatch.setattr(fetch_utils.requests, "get", lambda *args, **kwargs: response)


def test_fetch_free_licenses_ok(monkeypatch):
    mock_get(monkeypatch, FakeResponse(ok=True, text="1,2,3"))
    assert fetch_utils.fetch_free_licenses() == [1, 2, 3]


def test_fetch_free_licenses_not_ok(monkeypatch):
    mock_get(monkeypatch, FakeResponse(ok=False))
    assert fetch_utils.fetch_free_licenses() == []


def test_fetch_activated_licenses_via_game_library(monkeypatch):
    html = '..."appid":123,"appid":456,...'
    mock_get(monkeypatch, FakeResponse(ok=True, text=html))
    assert fetch_utils.fetch_activated_licenses_via_game_library("wokuma") == [123, 456]


def test_fetch_activated_licenses_via_game_library_not_ok(monkeypatch):
    mock_get(monkeypatch, FakeResponse(ok=False))
    assert fetch_utils.fetch_activated_licenses_via_game_library("wokuma") == []


def test_fetch_activated_licenses_via_userdata(monkeypatch):
    mock_get(monkeypatch, FakeResponse(ok=True, payload={"rgOwnedApps": [7, "8"]}))
    cookies = {"steamLoginSecure": "token"}
    assert fetch_utils.fetch_activated_licenses_via_userdata(cookies) == [7, 8]


def test_fetch_activated_licenses_via_userdata_not_ok(monkeypatch):
    mock_get(monkeypatch, FakeResponse(ok=False))
    assert fetch_utils.fetch_activated_licenses_via_userdata({}) == []


def test_load_activated_licenses_via_steamctl(tmp_path):
    fname = tmp_path / "steamctl_output.txt"
    fname.write_text("123 Game Name\n456 Other Game\n", encoding="utf-16")
    assert fetch_utils.load_activated_licenses_via_steamctl(str(fname)) == [123, 456]


def test_load_activated_licenses_via_steamctl_missing_file(tmp_path):
    fname = str(tmp_path / "missing.txt")
    assert fetch_utils.load_activated_licenses_via_steamctl(fname) == []
