"""IG score = share of planned work done (Amir 2026-12-18 "Yes, share of work")."""
import scene_intelligence.close_loops as cl


def _ev(a, d="2026-12-17"):
    return {"action": a, "handle": "x", "ts": f"{d}T12:15:00+01:00"}


def _pin(monkeypatch, follows=16, likes=19, unfollows=0, due=0):
    monkeypatch.setattr(cl, "_overdue_unfollows_remaining", lambda: due)
    monkeypatch.setattr(cl, "_ig_targets", lambda: {"ig_follow": follows, "ig_like": likes, "ig_unfollow": unfollows})
    monkeypatch.setattr(cl, "_plan_volumes", lambda d: {})
    monkeypatch.setattr(cl, "ig_caps", lambda: {"ig_follow": 40, "ig_like": 60, "ig_unfollow": 40})


def test_two_of_sixteen_follows_scores_low(monkeypatch):
    _pin(monkeypatch, follows=16, likes=9)
    events = [_ev("ig_follow")] * 2 + [_ev("ig_like")] * 5
    score, ded, _ = cl.score_ig_session(events, set(), "", 0)
    assert score == 3, (score, ded)        # 25% of planned work -> 3/10 (was 7)
    assert cl.volume_penalty(ded) == 7


def test_full_follows_with_one_missed_unfollow_stays_high(monkeypatch):
    _pin(monkeypatch, follows=15, likes=19, unfollows=1, due=1)
    events = [_ev("ig_follow")] * 15 + [_ev("ig_like")] * 19
    score, ded, _ = cl.score_ig_session(events, set(), "", 0)
    assert score == 9, (score, ded)        # 85% -> 9, half rounds up (was 7 under the flat -3 rule)


def test_everything_done_is_ten(monkeypatch):
    _pin(monkeypatch, follows=16, likes=19)
    events = [_ev("ig_follow")] * 16 + [_ev("ig_like")] * 19
    score, ded, _ = cl.score_ig_session(events, set(), "", 0)
    assert score == 10 and ded == []


def test_safety_halt_still_not_scored_on_volume(monkeypatch):
    _pin(monkeypatch)
    events = [_ev("ig_follow")] * 2 + [{"action": "session_halt", "reason": "safety: captcha", "ts": "2026-12-17T12:20:00+01:00"}]
    score, ded, _ = cl.score_ig_session(events, set(), "", 0)
    assert cl.volume_penalty(ded) == 0


def test_low_volume_days_do_not_arm_the_trend_pause():
    st = {"recent": [], "pauses": {"ig": None, "sc": None}}
    assert cl.record_score(st, "ig", "2026-12-17", 2, None, trend_score=10) is None
    assert cl.record_score(st, "ig", "2026-12-18", 3, None, trend_score=10) is None
    assert st["pauses"]["ig"] is None
    assert st["recent"][-1]["score"] == 3


def test_rule_problems_still_arm_the_trend_pause():
    st = {"recent": [], "pauses": {"ig": None, "sc": None}}
    cl.record_score(st, "ig", "2026-12-17", 4, None, trend_score=4)
    assert cl.record_score(st, "ig", "2026-12-18", 5, None, trend_score=5) is not None


def test_rule_score_ignores_volume_and_survives_the_clamp():
    ded = ["-5 cap violation: ig_like 40 > 28", "-7 work shortfall: 25% of planned work done (x)", "note: something"]
    assert cl.rule_score(ded) == 5
    assert cl.rule_score(["-7 work shortfall: 25% (x)"]) == 10
    assert cl.rule_score(["-5 a", "-4 b", "-3 c"]) == 0


def test_half_rounds_up(monkeypatch):
    _pin(monkeypatch, follows=16, likes=0)
    score, ded, _ = cl.score_ig_session([_ev("ig_follow")] * 4, set(), "", 0)
    assert score == 3, (score, ded)        # exactly 25% -> 3, not 2
