"""release_weekly_health counts promo from the send log when a release has no
campaign in the old promotion log (System 116)."""
import json
from datetime import date

import scene_intelligence.release_weekly_health as rwh

EVENTS = [
    {"type": "send", "id": "s0001", "person": "p0001", "release": "half-the-night-ep"},
    {"type": "send", "id": "s0002", "person": "p0002", "release": "half-the-night-ep"},
    {"type": "send", "id": "s0003", "person": "p0001", "release": "pinocchio-single"},
    {"type": "reply", "id": "r0001", "send": "s0001", "person": "p0001", "outcome": "thanks"},
    {"type": "reply", "id": "r0002", "send": "s0001", "person": "p0001", "outcome": "played"},
    {"type": "reply", "id": "r0003", "send": "s0003", "person": "p0001", "outcome": "pass"},
]


def test_send_log_counts_sends_and_the_latest_outcome_per_send():
    assert rwh.send_log_counts(EVENTS, "half-the-night-ep") == {"sent": 2, "played": 1}
    assert rwh.send_log_counts(EVENTS, "unknown-release") == {}


def _release(tmp_path, slug):
    p = tmp_path / (slug + ".json")
    p.write_text(json.dumps({"slug": slug, "release_date": "2026-12-11", "checklist": []}))
    return p


def test_a_release_without_an_old_campaign_reads_the_send_log(tmp_path, monkeypatch):
    monkeypatch.setattr(rwh, "_stage", lambda slug: "post")
    info = rwh.analyse_release(_release(tmp_path, "half-the-night-ep"), date(2026, 12, 16), {}, EVENTS)
    assert info["promo_counts"] == {"sent": 2, "played": 1}


def test_the_old_promotion_log_still_wins_for_its_own_releases(tmp_path, monkeypatch):
    monkeypatch.setattr(rwh, "_stage", lambda slug: "post")
    log = {"campaigns": {"half-the-night-ep": {"targets": [{"status": "sent"}]}}}
    info = rwh.analyse_release(_release(tmp_path, "half-the-night-ep"), date(2026, 12, 16), log, EVENTS)
    assert info["promo_counts"] == {"sent": 1}


def test_send_log_counts_people_not_lines_and_the_latest_reply_by_date():
    events = [
        {"type": "send", "id": "s0001", "person": "p0001", "release": "r"},
        {"type": "send", "id": "s0002", "person": "p0001", "release": "r"},   # a code to the same person
        {"type": "reply", "id": "r0001", "send": "s0002", "person": "p0001", "date": "2026-12-15", "outcome": "played"},
        {"type": "reply", "id": "r0002", "send": "s0001", "person": "p0001", "date": "2026-12-12", "outcome": "thanks"},
    ]
    assert rwh.send_log_counts(events, "r") == {"sent": 1, "played": 1}
