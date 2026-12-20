"""An unfollow that hits a gone page leaves the unfollow queue (2026-12-16)."""
import json

import scene_intelligence.ig_merge_session_log as m


def _tracker(tmp_path, monkeypatch, extra=None):
    row = {"username": "gone_one", "followed_at": "2026-11-02", "unfollow_after": "2026-11-09",
           "followed_back": False, "keep_following": False, "user_id": None}
    row.update(extra or {})
    other = dict(row, username="still_here")
    other.pop("page_gone_seen_at", None)
    p = tmp_path / "ig_follow_tracker.json"
    p.write_text(json.dumps({"active_follows": [row, other], "unfollowed_history": [], "stats": {}}))
    monkeypatch.setattr(m, "TRACKER_FILE", p)
    return p


def _skip(day, reason="page_unavailable", track="unfollow", handle="gone_one"):
    return {"ts": f"{day}T12:17:00+01:00", "action": "ig_skip", "handle": handle,
            "track": track, "reason": reason}


def _names(p, key):
    return [r["username"] for r in json.loads(p.read_text())[key]]


def test_first_sighting_only_marks(tmp_path, monkeypatch):
    p = _tracker(tmp_path, monkeypatch)
    c = m.update_tracker_from_events([_skip("2026-12-14")], "2026-12-14")
    assert c["page_gone_marked"] == 1 and c["page_gone_retired"] == 0
    t = json.loads(p.read_text())
    assert _names(p, "active_follows") == ["gone_one", "still_here"]
    assert t["active_follows"][0]["page_gone_seen_at"] == "2026-12-14"
    assert t["unfollowed_history"] == []


def test_same_day_repeat_does_not_retire(tmp_path, monkeypatch):
    p = _tracker(tmp_path, monkeypatch)
    m.update_tracker_from_events([_skip("2026-12-14"), _skip("2026-12-14")], "2026-12-14")
    assert "gone_one" in _names(p, "active_follows")


def test_second_day_moves_to_history_as_page_gone(tmp_path, monkeypatch):
    p = _tracker(tmp_path, monkeypatch, {"page_gone_seen_at": "2026-12-14"})
    c = m.update_tracker_from_events([_skip("2026-12-16")], "2026-12-16")
    assert c["page_gone_retired"] == 1 and c["unfollows_moved"] == 0
    t = json.loads(p.read_text())
    assert _names(p, "active_follows") == ["still_here"]
    h = t["unfollowed_history"][0]
    assert h["username"] == "gone_one" and h["source"] == "page_gone"
    assert h["unfollowed_date"] == "2026-12-16" and h["followed_date"] == "2026-11-02"
    assert t["stats"]["active_follows"] == 1


def test_other_skips_change_nothing(tmp_path, monkeypatch):
    p = _tracker(tmp_path, monkeypatch, {"page_gone_seen_at": "2026-12-14"})
    before = p.read_text()
    c = m.update_tracker_from_events([
        _skip("2026-12-16", reason="unfollow_did_not_register"),
        _skip("2026-12-16", track="reach"),
        _skip("2026-12-16", handle="not_tracked"),
    ], "2026-12-16")
    assert not any(c.values())
    assert json.loads(p.read_text()) == json.loads(before)
