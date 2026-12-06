"""Scene contacts skipped for "no post in 90 days" get the same 30-day rest as
"nothing new since the last like" (Amir 2026-12-04 "Yes, fix it")."""
from datetime import date

import scene_intelligence.ig_engagement as E


def _log(reason, action="ig_skip", platform="instagram", d="2026-12-02"):
    return {"log": {"deadhandle": [
        {"platform": platform, "action": action, "reason": reason, "date": d}]}}


def test_no_post_skips_count_for_the_rest():
    for reason in ("no_post_within_90d", "no_post_within_90d_newest_already_liked",
                   "no_post_within_90_days", "all_recent_sponsored_or_already_liked"):
        assert E.last_no_new_content_skip_date(_log(reason), "deadhandle") == date(2026, 12, 2)


def test_other_skips_likes_and_other_platforms_do_not_count():
    assert E.last_no_new_content_skip_date(_log("page_not_available"), "deadhandle") is None
    assert E.last_no_new_content_skip_date(_log("no_post_within_90d", action="ig_like"), "deadhandle") is None
    assert E.last_no_new_content_skip_date(_log("no_post_within_90d", platform="soundcloud"), "deadhandle") is None
    assert E.last_no_new_content_skip_date(_log("no_post_within_90d"), "someone_else") is None


def test_newest_matching_skip_wins():
    log = {"log": {"h": [
        {"platform": "instagram", "action": "ig_skip", "reason": "all_recent_x", "date": "2026-11-01"},
        {"platform": "instagram", "action": "ig_skip", "reason": "no_post_within_90d", "date": "2026-12-04"}]}}
    assert E.last_no_new_content_skip_date(log, "h") == date(2026, 12, 4)
