"""Followings floor (Amir 2026-11-30): discovery skips profiles that follow
fewer than DISCOVERY_MIN_FOLLOWINGS accounts (UTOP1A: 214 followers, follows 1),
keeps a user object without the field, and saves the number on the candidate
and on the tracker entry at follow time."""
import json

import scene_intelligence.sc_engagement as sc
import scene_intelligence.sc_weekly_health as wh


class _R:
    def __init__(self, body):
        self.status_code = 200
        self.headers = {"x-ratelimit-limit": "100", "x-ratelimit-remaining": "90",
                        "x-ratelimit-reset": "1792927350"}
        self._body = body

    def json(self):
        return self._body


def _user(uid, slug, followings):
    u = {"id": uid, "username": slug, "permalink": slug,
         "permalink_url": f"https://soundcloud.com/{slug}",
         "followers_count": 214, "track_count": 37, "description": "dark disco"}
    if followings is not None:
        u["followings_count"] = followings
    return u


def _run(monkeypatch, tmp_path, seeds=None):
    monkeypatch.setattr(sc, "SC_RATE", {"limit": None, "remaining": None, "reset": None})
    monkeypatch.setattr(sc, "SC_API_FAILURES", {})
    monkeypatch.setattr(sc, "_get_client_token", lambda: "tok")
    monkeypatch.setattr(sc, "SEED_ROTATION_FILE", tmp_path / "rot.json")
    monkeypatch.setattr(sc, "DISCOVERY_SEEDS", seeds or [])
    monkeypatch.setattr(sc, "ENRICHED_FILE", tmp_path / "none.json")
    monkeypatch.setattr(sc, "_load_never_engage_keys", lambda: set())
    monkeypatch.setattr(sc, "rejected_keys", lambda: (set(), set()))
    monkeypatch.setattr(sc.time, "sleep", lambda s: None)
    monkeypatch.setattr(sc, "fetch_recent_tracks", lambda uid: [{"x": 1}])
    monkeypatch.setattr(sc, "_has_own_uploads", lambda *a: True)
    monkeypatch.setattr(sc, "_track_age_days", lambda t: 10)
    monkeypatch.setattr(sc, "_genre_has_positive", lambda text: True)
    monkeypatch.setattr(sc, "_genre_has_blacklist", lambda text: False)
    body = [_user(101, "follows-one", 1), _user(102, "follows-fifty", 50),
            _user(103, "no-field", None)]
    monkeypatch.setattr(sc.requests, "get", lambda url, **k: _R(body))
    t = {"follows": [{"user_id": "9", "followed_back": True, "followers": 200}]}
    return sc.discover_related_artists([], t, {})


def test_floor_skips_low_followings_and_keeps_missing(monkeypatch, tmp_path):
    out = _run(monkeypatch, tmp_path)
    ids = {c["user_id"] for c in out}
    assert "101" not in ids
    assert {"102", "103"} <= ids
    by = {c["user_id"]: c for c in out}
    assert by["102"]["followings"] == 50
    assert by["103"]["followings"] is None
    # Seed saved per candidate (2026-11-30): the tracker seed "9" is a
    # followed-back account, not on DISCOVERY_SEEDS.
    assert by["102"]["seed_id"] == "9"
    assert by["102"]["seed_kind"] == "reciprocator"


def test_list_seed_is_marked_list(monkeypatch, tmp_path):
    monkeypatch.setattr(sc, "_reciprocator_seeds", lambda *a, **k: [])
    out = _run(monkeypatch, tmp_path, seeds=[{"name": "Seedy", "user_id": "77", "slug": "seedy"}])
    assert out and all(c["seed_kind"] == "list" and c["seed_name"] == "Seedy" for c in out)


def test_health_serializer_keeps_followings(monkeypatch, tmp_path):
    monkeypatch.setattr(wh, "BASE", tmp_path)
    raw = [{"user_id": "102", "sc_url": "https://soundcloud.com/x", "followings": 50,
            "seed_id": "9", "seed_name": "S", "seed_kind": "reciprocator"}]
    import types
    fake = types.SimpleNamespace(load_eng_log=lambda: {}, build_si_queue=lambda e: [],
                                 discover_related_artists=lambda q, t, e: raw)
    import scene_intelligence
    monkeypatch.setattr(scene_intelligence, "sc_engagement", fake, raising=False)
    monkeypatch.setitem(__import__("sys").modules, "scene_intelligence.sc_engagement", fake)
    clean = wh.run_discovery({"follows": []})
    assert clean[0]["followings"] == 50
    assert clean[0]["seed_name"] == "S" and clean[0]["seed_kind"] == "reciprocator"


def test_candidate_followings_lookup(monkeypatch, tmp_path):
    monkeypatch.setattr(sc, "SI_DIR", tmp_path)
    (tmp_path / "discovery_candidates_20261129.json").write_text(json.dumps(
        {"candidates": [{"user_id": "102", "followings": 50}]}))
    (tmp_path / "discovery_candidates_20261130.json").write_text(json.dumps(
        {"candidates": [{"user_id": "102"}]}))
    assert sc._candidate_followings("102") == 50
    assert sc._candidate_followings("999") is None


def test_planned_sweep_unfollow_is_not_churn(monkeypatch, tmp_path, capsys):
    """Amir 2026-12-01: tagged quiet mutuals log without a CHURN ALERT; an
    untagged reciprocator still alarms."""
    import sys as _sys
    tracker = {"follows": [
        {"user_id": "1", "name": "Quiet", "followed_back": True, "planned_sweep": "quiet-mutual 2026-12-01"},
        {"user_id": "2", "name": "Loud", "followed_back": True}],
        "stats": {}}
    saved = {}
    monkeypatch.setattr(sc, "load_follow_tracker", lambda: tracker)
    monkeypatch.setattr(sc, "_save_follow_tracker", lambda t: saved.update(t=t))
    monkeypatch.setattr(sc, "load_eng_log", lambda: {})
    logged = []
    monkeypatch.setattr(sc, "log_sc_action", lambda k, a, extra, log: logged.append(extra))
    monkeypatch.setattr(sc, "save_eng_log", lambda log: None)
    monkeypatch.setattr(sc, "print_day_budget", lambda log: None)
    for uid in ("1", "2"):
        monkeypatch.setattr(_sys, "argv", ["sc_engagement.py", "--log-action", "--action-type",
                                           "sc_unfollow", "--user-id", uid])
        sc.main()
    out = capsys.readouterr().out
    assert out.count("CHURN ALERT") == 1 and "Loud" in out.split("CHURN ALERT")[1]
    assert logged[0].get("planned_sweep") and not logged[0].get("churn_alert")
    assert logged[1].get("churn_alert")
