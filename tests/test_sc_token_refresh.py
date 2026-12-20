"""SoundCloud token refresh (2026-12-18).

The engine's refresh was rejected by SoundCloud (HTTP 400 invalid_request)
because it sent the client keys only as a Basic header; the stats collector
then refreshed the token itself and saved it WITHOUT obtained_at, so the
engine never refreshed again and every API call returned 401.
"""
import json
import os
import stat

from scene_intelligence import sc_engagement as eng
from stats import collectors


class _Resp:
    def __init__(self, status=200, payload=None):
        self.status_code = status
        self._payload = payload or {}
        self.text = json.dumps(self._payload)

    def json(self):
        return self._payload


def _capture(monkeypatch, module, resp):
    calls = []

    def fake_post(url, **kw):
        calls.append((url, kw))
        return resp

    monkeypatch.setattr(module.requests, "post", fake_post)
    return calls


def test_engine_refresh_sends_client_keys_in_the_body(tmp_path, monkeypatch):
    tok = tmp_path / "tok.json"
    monkeypatch.setattr(eng, "TOKEN_FILE", tok)
    monkeypatch.setattr(eng, "SC_CLIENT_ID", "cid")
    monkeypatch.setattr(eng, "SC_CLIENT_SECRET", "sec")
    calls = _capture(monkeypatch, eng, _Resp(200, {"access_token": "new", "expires_in": 3599}))

    out = eng._refresh_token({"access_token": "old", "refresh_token": "r1"})

    url, kw = calls[0]
    assert url == eng.SC_TOKEN_URL
    assert kw["data"]["grant_type"] == "refresh_token"
    assert kw["data"]["refresh_token"] == "r1"
    assert kw["data"]["client_id"] == "cid"
    assert kw["data"]["client_secret"] == "sec"
    assert "Authorization" not in (kw.get("headers") or {})
    assert out["access_token"] == "new"
    saved = json.loads(tok.read_text())
    assert saved["obtained_at"] > 0
    assert saved["refresh_token"] == "r1"  # kept when the reply omits it


def test_engine_refresh_failure_leaves_the_file_alone(tmp_path, monkeypatch):
    tok = tmp_path / "tok.json"
    tok.write_text('{"access_token": "old", "refresh_token": "r1"}')
    monkeypatch.setattr(eng, "TOKEN_FILE", tok)
    monkeypatch.setattr(eng, "SC_CLIENT_ID", "cid")
    monkeypatch.setattr(eng, "SC_CLIENT_SECRET", "sec")
    _capture(monkeypatch, eng, _Resp(400, {"error": "invalid_request"}))

    assert eng._refresh_token({"access_token": "old", "refresh_token": "r1"}) is None
    assert json.loads(tok.read_text())["access_token"] == "old"


def test_collector_refresh_stamps_obtained_at_and_keeps_refresh_token(tmp_path, monkeypatch):
    tok = tmp_path / "tok.json"
    tok.write_text('{"access_token": "old", "refresh_token": "r1", "obtained_at": 1.0}')
    monkeypatch.setattr(collectors, "SC_TOKEN_FILE", tok)
    monkeypatch.setattr(collectors, "SC_CLIENT_ID", "cid")
    monkeypatch.setattr(collectors, "SC_CLIENT_SECRET", "sec")
    _capture(monkeypatch, collectors, _Resp(200, {"access_token": "new", "expires_in": 3599}))

    assert collectors._sc_refresh_token() == "new"

    saved = json.loads(tok.read_text())
    assert saved["access_token"] == "new"
    assert saved["obtained_at"] > 1.0
    assert saved["refresh_token"] == "r1"
    assert stat.S_IMODE(os.stat(tok).st_mode) == 0o600


def test_collector_refresh_takes_a_new_refresh_token_when_given(tmp_path, monkeypatch):
    tok = tmp_path / "tok.json"
    tok.write_text('{"access_token": "old", "refresh_token": "r1"}')
    monkeypatch.setattr(collectors, "SC_TOKEN_FILE", tok)
    monkeypatch.setattr(collectors, "SC_CLIENT_ID", "cid")
    monkeypatch.setattr(collectors, "SC_CLIENT_SECRET", "sec")
    _capture(monkeypatch, collectors, _Resp(200, {"access_token": "new", "refresh_token": "r2"}))

    collectors._sc_refresh_token()

    assert json.loads(tok.read_text())["refresh_token"] == "r2"
