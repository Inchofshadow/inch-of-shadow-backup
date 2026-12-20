"""2026-12-16: follow-ups to the 6-day IG week (Opus read of 445a30f).

1. The follower-list fetch keeps its 50 calls on the day it is due: the audit
   is cut instead of the fetch being skipped without a word.
2. A skipped fetch is logged.
3. The unfollow precheck runs on the new session days (Tue, Thu).
4. The heartbeat alarm fits six sessions a week.
"""
import json
from datetime import date, datetime

import scene_intelligence.ig_dispatcher as D
import scene_intelligence.ig_heartbeat as H

TUE = date(2026, 12, 1)
SUN = date(2026, 12, 6)


def test_audit_is_cut_so_the_list_fetch_fits_on_the_heaviest_day():
    # 300 cap, 1 stats call already claimed: 299 left; precheck 22, builder 8 x 9.
    cut = D.audit_after_lists_reserve(TUE, 80, 8, 299)
    assert cut == 77                               # (299 - 22 - 72 - 50) // 2
    assert 22 + 72 + 2 * cut + D.FOLLOW_FLAGS_CALLS <= 299


def test_audit_untouched_when_there_is_room_and_never_negative():
    assert D.audit_after_lists_reserve(TUE, 80, 0, 299) == 80
    assert D.audit_after_lists_reserve(SUN, 80, 0, 210) == 80     # Sunday: no precheck
    assert D.audit_after_lists_reserve(TUE, 80, 8, 100) == 0


def test_lists_fetch_due_only_on_session_days_with_old_lists(monkeypatch):
    monkeypatch.setattr(D, "FOLLOW_FLAGS_WRITE", False)
    monkeypatch.setattr(D, "FOLLOW_LISTS_SESSION_DAYS_ONLY", True)
    monkeypatch.setattr(D, "follow_lists_age_days", lambda t: 9)
    assert D.lists_fetch_due(TUE) is True
    assert D.lists_fetch_due(SUN) is False
    monkeypatch.setattr(D, "follow_lists_age_days", lambda t: 2)
    assert D.lists_fetch_due(TUE) is False


def _day(monkeypatch, *, lists_age, left):
    for name, val in (("vetted_pool_depth", lambda: 5), ("unvetted_pending", lambda: 150),
                      ("provider_requests_left", lambda: None), ("_provider_si_upkeep", lambda *a, **k: False),
                      ("_local_hygiene", lambda *a: None), ("_run_alarms", lambda t: None),
                      ("_audit_fill_budget", lambda: True), ("_seed_yield_report", lambda t: None),
                      ("_seed_pool_upkeep", lambda *a: None),
                      ("follow_lists_age_days", lambda t: lists_age),
                      ("provider_budget_left", lambda t: left)):
        monkeypatch.setattr(D, name, val)
    monkeypatch.setattr(D, "provider_plan", lambda *a: {"audit": 80, "builder": list("abcdefgh")})
    logged, jobs = [], []
    monkeypatch.setattr(D, "_log", lambda dec, why="", outcome="": logged.append((dec, why)))
    monkeypatch.setattr(D, "_run_job", lambda cmd, label, dr: jobs.append((label, cmd)) or "ok")
    D._provider_day(TUE, dry_run=True)
    return logged, jobs


def test_provider_day_cuts_the_audit_and_says_so_when_lists_are_due(monkeypatch):
    logged, jobs = _day(monkeypatch, lists_age=9, left=299)
    audit = [cmd for label, cmd in jobs if label == "freshness audit"][0]
    assert audit[-1] == "77"
    assert any("follower-list fetch due today: audit 80 -> 77" in why for _d, why in logged)


def test_provider_day_keeps_the_full_audit_when_lists_are_fresh(monkeypatch):
    logged, jobs = _day(monkeypatch, lists_age=1, left=299)
    audit = [cmd for label, cmd in jobs if label == "freshness audit"][0]
    assert audit[-1] == "80"
    assert not any("follower-list fetch due" in why for _d, why in logged)


def test_precheck_runs_first_on_a_tuesday(monkeypatch):
    _logged, jobs = _day(monkeypatch, lists_age=1, left=299)
    assert jobs[0][0] == "unfollow precheck"


def test_a_skipped_list_fetch_is_logged(monkeypatch):
    monkeypatch.setattr(D, "FOLLOW_FLAGS_WRITE", False)
    monkeypatch.setattr(D, "FOLLOW_LISTS_SESSION_DAYS_ONLY", True)
    monkeypatch.setattr(D, "provider_budget_left", lambda t: 45)
    monkeypatch.setattr(D, "follow_lists_age_days", lambda t: 9)
    monkeypatch.setattr(D, "stale_contacts_count", lambda t: 0)
    logged, jobs = [], []
    monkeypatch.setattr(D, "_log", lambda dec, why="", outcome="": logged.append((dec, why)))
    monkeypatch.setattr(D, "_run_job", lambda cmd, label, dr: jobs.append(label) or "ok")
    assert D._provider_si_upkeep(TUE, False, None) is False
    assert jobs == []
    assert any("only 45 provider calls left (need 50)" in why for _d, why in logged)


def _beat(monkeypatch, tmp_path, last, now):
    log = tmp_path / "dispatch-log.md"
    log.write_text("x")
    state = tmp_path / "autonomy_state.json"
    state.write_text(json.dumps({"processed": {"ig": [last]}, "pauses": {"ig": None}}))
    monkeypatch.setattr(H, "DISPATCH_LOG", log)
    monkeypatch.setattr(H, "STATE", state)
    lines = []
    monkeypatch.setattr(H, "_log", lambda msg: lines.append(msg))
    monkeypatch.setattr(H, "_notify", lambda msg: None)

    class _R:
        returncode = 0
        stdout = stderr = ""
    monkeypatch.setattr(H.subprocess, "run", lambda *a, **k: _R())

    class _Now(datetime):
        @classmethod
        def now(cls, tz=None):
            return now
    monkeypatch.setattr(H, "datetime", _Now)
    H.main()
    return [l for l in lines if "no IG session processed" in l]


def test_heartbeat_quiet_on_sunday_after_a_saturday_session(monkeypatch, tmp_path):
    assert _beat(monkeypatch, tmp_path, "2026-12-19", datetime(2026, 12, 20, 22, 30)) == []


def test_heartbeat_alarms_when_monday_was_missed(monkeypatch, tmp_path):
    got = _beat(monkeypatch, tmp_path, "2026-12-19", datetime(2026, 12, 21, 22, 30))
    assert got and "2d" in got[0]


# 2026-12-16 reorder: on a list-fetch day the fetch and the verification run
# before the unfollow precheck, so unfollows resume the same day.
def _upkeep_spy(monkeypatch):
    seen = []
    monkeypatch.setattr(D, "_provider_si_upkeep",
                        lambda t, dr, bal, lists_done=False: seen.append(lists_done) or False)
    return seen


def test_list_fetch_runs_before_the_precheck_when_due(monkeypatch):
    monkeypatch.setattr(D, "FOLLOW_FLAGS_WRITE", False)
    monkeypatch.setattr(D, "FOLLOW_LISTS_SESSION_DAYS_ONLY", True)
    _logged, jobs = _day(monkeypatch, lists_age=7, left=299)
    labels = [j[0] for j in jobs]
    assert labels[:3] == ["SI follow flags", "follow-back verification", "unfollow precheck"]
    assert labels.count("SI follow flags") == 1


def test_upkeep_is_told_the_fetch_was_handled(monkeypatch):
    _day(monkeypatch, lists_age=7, left=299)          # sets the stubs
    seen = _upkeep_spy(monkeypatch)
    monkeypatch.setattr(D, "follow_lists_age_days", lambda t: 7)
    D._provider_day(TUE, dry_run=True)
    assert seen == [True]


def test_short_calls_note_is_logged_once(monkeypatch):
    monkeypatch.setattr(D, "FOLLOW_FLAGS_WRITE", False)
    monkeypatch.setattr(D, "FOLLOW_LISTS_SESSION_DAYS_ONLY", True)
    logged, jobs = _day(monkeypatch, lists_age=7, left=40)
    labels = [j[0] for j in jobs]
    assert "SI follow flags" not in labels and labels[0] == "unfollow precheck"
    assert sum("list fetch waits" in w for _d, w in logged) == 1


def test_upkeep_still_fetches_on_its_own(monkeypatch):
    monkeypatch.setattr(D, "FOLLOW_FLAGS_WRITE", False)
    monkeypatch.setattr(D, "FOLLOW_LISTS_SESSION_DAYS_ONLY", False)
    monkeypatch.setattr(D, "follow_lists_age_days", lambda t: 9)
    monkeypatch.setattr(D, "provider_budget_left", lambda t: 299)
    monkeypatch.setattr(D, "is_sweep_day", lambda t: True)
    jobs = []
    monkeypatch.setattr(D, "_log", lambda *a, **k: None)
    monkeypatch.setattr(D, "_run_job", lambda cmd, label, dr: jobs.append(label) or "ok")
    assert D._provider_si_upkeep(SUN, True, None) is True
    assert jobs[:2] == ["SI follow flags", "follow-back verification"]
