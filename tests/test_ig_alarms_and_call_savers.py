"""Three alarms + two call savers (Amir 2026-11-29: "build the 3 alarms and
the 2 call savers"), after the 11-21..11-28 pool drain.

Alarms (zero calls): builder adds < 5 names twice running; a job fails the
same way three runs running; pool < 15 or unchecked < 50 in the 20:00 digest.
Savers: follower-list fetch on session days only; the audit treats its claim
as a call budget and returns unused calls to the ledger.
"""
import json
from datetime import date

import pytest

import scene_intelligence.ig_audit_queue_freshness as audit
import scene_intelligence.ig_daily_ledger as L
import scene_intelligence.ig_dispatcher as D
import scene_intelligence.si_follow_flags as F
from stats import socials_digest as sd


def _b(day, added):
    return (f"- {day}T09:32:10 — **run: queue builder (provider)** — unchecked names 15 < floor — "
            f"exit 0;  / Queue updated: 1606 total entries (added {added} new) / Saved to x.json")


def _flags(day, code=2, n=664):
    return (f"- {day}T09:33:53 — **run: SI follow flags (provider)** — own lists 18d old — exit {code}; "
            f"[FLAGS] fetched {n} followers in 48 calls -> failed-own-lists-{day}.json / "
            f"[FLAGS] failed-own-lists-{day}.json not used: followers list incomplete. Nothing written.")


# --- alarm 1: builder -------------------------------------------------------

def test_builder_alarm_after_two_thin_runs():
    log = "\n".join([_b("2026-11-26", 40), _b("2026-11-27", 0), _b("2026-11-28", 2)])
    got = D.log_alarms(log, date(2026, 11, 28))
    assert len(got) == 1 and "queue builder added 0 and 2 new names" in got[0]


def test_builder_alarm_quiet_when_one_run_was_fine_or_it_did_not_run_today():
    assert D.log_alarms("\n".join([_b("2026-11-27", 30), _b("2026-11-28", 2)]), date(2026, 11, 28)) == []
    assert D.log_alarms("\n".join([_b("2026-11-27", 0), _b("2026-11-28", 4)]), date(2026, 11, 29)) == []
    assert D.log_alarms(_b("2026-11-28", 0), date(2026, 11, 28)) == []   # one run only


# --- alarm 2: same failure three runs running -------------------------------

def test_same_failure_three_runs_fires_once_numbers_ignored():
    log = "\n".join([_flags("2026-11-26", n=680), _flags("2026-11-27", n=690), _flags("2026-11-28")])
    got = D.log_alarms(log, date(2026, 11, 28))
    assert len(got) == 1 and got[0].startswith("SI follow flags (provider) failed the same way")
    assert "followers list incomplete" in got[0]


def test_failure_alarm_quiet_on_two_runs_a_success_or_a_different_error():
    two = "\n".join([_flags("2026-11-27"), _flags("2026-11-28")])
    assert D.log_alarms(two, date(2026, 11, 28)) == []
    mixed = "\n".join([_flags("2026-11-26"), _flags("2026-11-27", code=0), _flags("2026-11-28")])
    assert D.log_alarms(mixed, date(2026, 11, 28)) == []
    other = "\n".join([_flags("2026-11-26"), _flags("2026-11-27"),
                       "- 2026-11-28T09:33:53 — **run: SI follow flags (provider)** — x — exit 1; "
                       "stderr: provider cap 300/day"])
    assert D.log_alarms(other, date(2026, 11, 28)) == []


def test_alarms_are_logged_and_notified(tmp_path, monkeypatch):
    log = tmp_path / "dispatch-log.md"
    log.write_text("\n".join([_b("2026-11-27", 0), _b("2026-11-28", 1)]) + "\n")
    monkeypatch.setattr(D, "LOG_PATH", log)
    seen = []
    monkeypatch.setattr(D, "_notify", lambda title, msg: seen.append(msg))
    D._run_alarms(date(2026, 11, 28))
    assert len(seen) == 1 and "**alarm**" in log.read_text()


# --- alarm 3: digest line ----------------------------------------------------

@pytest.mark.parametrize("pool,unchecked,fires", [(6, 15, True), (14, 500, True), (40, 49, True),
                                                  (15, 50, False), (30, 300, False)])
def test_digest_supply_line(pool, unchecked, fires):
    needs = []
    sd.ig_supply_need(needs, pool=pool, unchecked=unchecked)
    assert bool(needs) is fires
    if fires:
        assert needs[0] == (f"IG follow supply low: pool {pool} (alarm below 15), "
                            f"unchecked names {unchecked} (alarm below 50)")


def test_digest_supply_line_replaces_the_older_pool_low_line():
    needs = ["IG follow pool low (6 vetted)", "IG session scored 6/10"]
    sd.ig_supply_need(needs, pool=6, unchecked=15)
    assert needs == ["IG session scored 6/10",
                     "IG follow supply low: pool 6 (alarm below 15), unchecked names 15 (alarm below 50)"]


# --- saver 1: list fetch on session days only -------------------------------

def _upkeep(monkeypatch, day):
    monkeypatch.setattr(D, "provider_budget_left", lambda t: 100)
    monkeypatch.setattr(D, "stale_contacts_count", lambda t: 0)
    monkeypatch.setattr(D, "follow_lists_age_days", lambda t: 20)
    monkeypatch.setattr(D, "_log", lambda *a, **k: None)
    jobs = []
    monkeypatch.setattr(D, "_run_job", lambda cmd, label, dr: jobs.append((label, cmd)) or "exit 0")
    D._provider_si_upkeep(day, False, None)
    return jobs


@pytest.mark.parametrize("day", [date(2026, 11, 30), date(2026, 12, 1), date(2026, 12, 2), date(2026, 12, 3), date(2026, 12, 4), date(2026, 12, 5)])   # Mon to Sat since 2026-12-16
def test_lists_fetched_on_session_days(monkeypatch, day):
    jobs = _upkeep(monkeypatch, day)
    assert [j[0] for j in jobs] == ["SI follow flags", "follow-back verification"]
    assert jobs[0][1][-2:] == ["--fetch", "--lists-only"]


@pytest.mark.parametrize("day", [date(2026, 11, 29), date(2026, 12, 6)])   # Sundays; Tue/Thu are session days since 2026-12-16
def test_no_list_fetch_on_other_days(monkeypatch, day):
    assert _upkeep(monkeypatch, day) == []


def test_every_day_again_when_the_switch_is_off_or_the_write_is_back(monkeypatch):
    monkeypatch.setattr(D, "FOLLOW_LISTS_SESSION_DAYS_ONLY", False)
    assert len(_upkeep(monkeypatch, date(2026, 12, 6))) == 2
    monkeypatch.setattr(D, "FOLLOW_LISTS_SESSION_DAYS_ONLY", True)
    monkeypatch.setattr(D, "FOLLOW_FLAGS_WRITE", True)
    jobs = _upkeep(monkeypatch, date(2026, 12, 6))
    assert jobs[0][1][-2:] == ["--fetch", "--apply"]


def test_lists_only_exits_zero_on_a_partial_list(tmp_path, monkeypatch, capsys):
    f = tmp_path / "failed-own-lists-2026-11-30.json"
    f.write_text(json.dumps({"followers": [{"username": "a"}], "following": [],
                             "followers_complete": False}))
    monkeypatch.setattr(F, "fetch_lists", lambda today: f)
    monkeypatch.setattr("sys.argv", ["si_follow_flags.py", "--fetch", "--lists-only"])
    assert F.main() == 0
    f.write_text(json.dumps({"followers": [], "following": []}))
    assert F.main() == 2     # nothing came back: still a failure


# --- saver 2: audit call budget + ledger settle -----------------------------

def _audit_setup(tmp_path, monkeypatch, bios):
    q = tmp_path / "ig_target_list.json"
    q.write_text(json.dumps({"_meta": {}, "queue": [{"username": h, "status": "pending"} for h in bios]}))
    monkeypatch.setattr(audit, "QUEUE_FILE", q)

    def fake_profile(session, username):
        return {"data": {"user": {"username": username, "id": "1", "biography": bios[username],
                                  "full_name": "", "is_private": False, "is_verified": False,
                                  "edge_followed_by": {"count": 900}, "edge_follow": {"count": 500},
                                  "edge_owner_to_timeline_media": {"count": 60}}}}
    monkeypatch.setattr(audit, "_fetch_profile", fake_profile)
    monkeypatch.setattr(audit, "_fetch_user_feed", lambda s, uid, count=3: [])
    monkeypatch.setattr(audit, "_PROVIDER", object())
    monkeypatch.setattr(audit.time, "sleep", lambda s: None)
    return q


def test_budget_takes_more_names_when_names_fail_cheaply(tmp_path, monkeypatch):
    bios = {f"plain{i}": "just me" for i in range(10)}       # scene unknown: 1 call each
    q = _audit_setup(tmp_path, monkeypatch, bios)
    audit.audit(3, dry_run=False, max_age=60, max_calls=6)   # old rule: 3 names
    done = [e for e in json.loads(q.read_text())["queue"] if e.get("audit_date")]
    assert len(done) == 5 and audit.CALLS_MADE == 5          # a 6th name could need 2 calls


def test_budget_is_never_crossed_by_full_checks(tmp_path, monkeypatch):
    bios = {f"dj{i}": "techno dj, berlin" for i in range(10)}   # pass: profile + feed = 2 calls
    q = _audit_setup(tmp_path, monkeypatch, bios)
    audit.audit(3, dry_run=False, max_age=60, max_calls=6)
    done = [e for e in json.loads(q.read_text())["queue"] if e.get("audit_date")]
    assert len(done) == 3 and audit.CALLS_MADE == 6


def test_without_a_budget_the_count_rules_as_before(tmp_path, monkeypatch):
    bios = {f"plain{i}": "just me" for i in range(10)}
    q = _audit_setup(tmp_path, monkeypatch, bios)
    audit.audit(3, dry_run=False, max_age=60)
    assert len([e for e in json.loads(q.read_text())["queue"] if e.get("audit_date")]) == 3


def test_settle_returns_unused_calls_and_never_raises_a_claim(tmp_path):
    led = tmp_path / "ledger.json"
    led.write_text(json.dumps({"runs": [
        {"date": "2026-11-30", "script": "ig_audit_queue_freshness", "kind": "provider", "est_calls": 154},
        {"date": "2026-11-30", "script": "ig_queue_builder", "kind": "provider", "est_calls": 72}]}))
    assert L.settle_provider_claim("ig_audit_queue_freshness", "2026-11-30", 110, path=led) == 44
    assert L.provider_calls_today("2026-11-30", led) == 182
    run = json.loads(led.read_text())["runs"][0]
    assert run["est_calls"] == 110 and run["claimed_calls"] == 154
    assert L.settle_provider_claim("ig_audit_queue_freshness", "2026-11-30", 500, path=led) == 0
    assert L.provider_calls_today("2026-11-30", led) == 182


def test_settle_touches_only_the_newest_run_of_the_day(tmp_path):
    # Fable gate 11-30: a second audit run must not shrink the first run's count.
    led = tmp_path / "ledger.json"
    led.write_text(json.dumps({"runs": [
        {"date": "2026-11-30", "script": "ig_audit_queue_freshness", "kind": "provider", "est_calls": 154},
        {"date": "2026-11-30", "script": "ig_audit_queue_freshness", "kind": "provider", "est_calls": 60}]}))
    assert L.settle_provider_claim("ig_audit_queue_freshness", "2026-11-30", 20, path=led) == 40
    runs = json.loads(led.read_text())["runs"]
    assert runs[0]["est_calls"] == 154 and "claimed_calls" not in runs[0]
    assert runs[1]["est_calls"] == 20 and runs[1]["claimed_calls"] == 60
    assert L.provider_calls_today("2026-11-30", led) == 174


def test_dispatcher_passes_fill_budget_and_keeps_count_last(monkeypatch):
    monkeypatch.setattr(D, "_audit_fill_budget", lambda: True)
    for name, val in (("vetted_pool_depth", lambda: 5), ("unvetted_pending", lambda: 500),
                      ("provider_requests_left", lambda: None), ("_provider_si_upkeep", lambda *a, **k: False),
                      ("_local_hygiene", lambda *a: None), ("_run_alarms", lambda t: None)):
        monkeypatch.setattr(D, name, val)
    monkeypatch.setattr(D, "provider_plan", lambda *a: {"audit": 77, "builder": []})
    monkeypatch.setattr(D, "_log", lambda *a, **k: None)
    jobs = []
    monkeypatch.setattr(D, "_run_job", lambda cmd, label, dr: jobs.append(cmd) or "ok")
    D._provider_day(date(2026, 12, 6), dry_run=True)   # a Sunday: no precheck job first
    assert jobs[0][-3:] == ["--fill-budget", "--count", "77"]


def test_notify_passes_text_as_arguments_not_script(monkeypatch):
    # Security review 11-29: a quote in job output must not reach AppleScript source.
    calls = []
    monkeypatch.setattr(D.subprocess, "run", lambda cmd, **k: calls.append(cmd))
    evil = 'x" & (do shell script "touch /tmp/pwned") & "'
    D._notify("IG dispatcher alarm", evil)
    cmd = calls[0]
    script = [cmd[i + 1] for i, a in enumerate(cmd) if a == "-e"]
    assert all("pwned" not in part for part in script)
    assert cmd[cmd.index("--") + 1] == evil
