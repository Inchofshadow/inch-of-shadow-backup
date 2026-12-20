# SC pool check, 2026-12-15 (first day after pool fix A, commit aaa5ba2)

Read-only check, run 12:30 from files on disk. No SoundCloud API call, no Chrome, no code or data change.

| | Before (12-14) | Today (12-15) |
|---|---|---|
| Candidates in the discovery file | 106 | 57 |
| From list seeds | 0 | 8 |
| From reciprocator seeds | 106 (all) | 49 |
| Eligible | 52 | 35 (counted 12:30, after the session) |
| Follows / likes / unfollows | 20 / 20 / 20 | 20 / 20 / 20 |
| Rejects | 34 | 2 |
| Reject share, rejects / (rejects + follows) | 63% (34 of 54) | 9% (2 of 22) |
| Reject share as noted before the fix | about 40% of opened | not measurable (opened count is not in the files) |

- Rejects fell from 34 to 2 for the same 20 follows. The reject share by the formula is 9% today against 63% on 12-14 (and against the "about 40%" noted before the fix).
- The two rejects: 1 house (Holla die Waldfee, reciprocator seed Malika Marquardt), 1 EDM / trap (IBA or IB, list seed iptamenosdiscos). No ambient, drum & bass, pop or trance rejects.
- The pool is smaller and still mostly reciprocator: 57 candidates, 8 from list seeds (14%). Of those 8: 1 followed (norti), 1 rejected, 6 not touched. 19 of the 20 follows came from reciprocator seeds. 35 are still eligible after the session.

Sources: `scene_intelligence/discovery_candidates_20261215.json`, `sc_engagement.eligible_candidates()`, `scene_intelligence/engagement_log.json`, `scene_intelligence/sc_rejected_candidates.json`.
