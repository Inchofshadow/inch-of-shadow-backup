"""--plan-unfollows subtracts unfollows already logged today (Amir 2026-12-07).
12-06: the 10:00 run logged 20, the 21:58 re-run planned 20 more and hit 21."""
from datetime import date

import scene_intelligence.sc_engagement as sc


def _log(day, n):
    return {"log": {f"k{i}": [{"date": day, "platform": "soundcloud", "action": "sc_unfollow"}]
                    for i in range(n)}}


def test_cap_reached_plans_zero(monkeypatch):
    monkeypatch.setattr(sc, "UNFOLLOW_CATCHUP_DAYS", {})
    assert sc.unfollow_plan_limit(20, _log("2026-12-06", 20), date(2026, 12, 6)) == (20, 20, 0)


def test_partial_day_plans_the_rest(monkeypatch):
    monkeypatch.setattr(sc, "UNFOLLOW_CATCHUP_DAYS", {})
    assert sc.unfollow_plan_limit(20, _log("2026-12-06", 12), date(2026, 12, 6))[2] == 8


def test_other_days_and_other_actions_do_not_count(monkeypatch):
    monkeypatch.setattr(sc, "UNFOLLOW_CATCHUP_DAYS", {})
    log = _log("2026-12-05", 20)
    log["log"]["x"] = [{"date": "2026-12-06", "platform": "soundcloud", "action": "sc_like"}]
    assert sc.unfollow_plan_limit(20, log, date(2026, 12, 6)) == (20, 0, 20)


def test_catchup_day_lane1_gets_full_batch_and_leaves_room_for_sweep(monkeypatch):
    monkeypatch.setattr(sc, "UNFOLLOW_CATCHUP_DAYS", {"2026-12-07": 44})
    cap, done, limit = sc.unfollow_plan_limit(20, _log("2026-12-07", 0), date(2026, 12, 7))
    assert (cap, done, limit) == (64, 0, 20)
    assert cap - limit >= 31   # sweep run 5 list fits after lane 1
