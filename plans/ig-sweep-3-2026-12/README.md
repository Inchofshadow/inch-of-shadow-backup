# IG sweep 3 (built 2026-11-30)

Asked by Amir 11-30 ("A and B / both"; B = sweep 3 on his older, manual follows). Goal: ratio 1.2 by Dec 31.
Follow-back source: the 12 HikerAPI follower lists of the last 12 days (Amir 11-30: "Hiker and i will do another export if needed").

- Picks page: https://claude.ai/artifact/Lcxmgqej4BuEYSKZgmgTCN (private; db collection `picks`, doc id = IG user id, field `choice` keep|unfollow, same as sweeps 1 and 2). Page source: `plans/ig-sweep-3-page/index.html`.
- Rebuild: `.venv/bin/python plans/ig-sweep-3-2026-12/build_list.py`, then `build_page.py` (runs `cross_check.py` itself), then publish the page file again.
- `profiles.json` = the sweep 2 profiles of the same accounts (no new HikerAPI calls). Pictures are read from the sweep 2 and sweep 1 `pics/` folders.

## Counts (11-30 09:33 following list, profile 1,043 followers / 912 following)

| Step | Count |
|---|---|
| Following list on disk | 910 |
| In a follower list of the last 12 days (union 1,048) | 647 |
| Not following back | 263 |
| minus engine-tracked (normal sessions handle them) | 115 |
| minus personal network | 5 |
| = older, manual follows | 143 |
| minus blocked | 1 |
| minus outreach contacts (outreach-batches.json) | 11 |
| minus Half the Night send list, held until 2026-12-21 | 32 |
| minus sweep 1 + 2 results still followed | 0 (194 names, none followed again) |
| = candidates.json | 99 |
| minus booking / DM contacts (cross_check.json, stay followed, as in sweep 2) | 31 |
| = on the page | 68 |

Of the 68: 1 new (indie.dance.collective, no profile data yet), 67 were on the sweep 2 page and stayed
(60 he tapped Keep, 7 untapped with suggestion keep). Rows he tapped Keep start open, with no suggestion.
protected / keep_following: 0 hits (those accounts are all in the follower lists or in the groups above).

Difference to the brief: sweep 2 showed 87 names on its page, not 118 (118 candidates minus 31 contacts);
18 of his 20 unfollows came from the page, 2 were chat extras.

Not done here: run dates, scheduled tasks, `ig_sweep.py` wiring for sweep 3 (it knows only sweep 1 + 2 files), any click.

## Update 11-30, later (Amir: "ok if they are only booking option i will pass that", then "yes put the 19 on the page")

Of the 31 contacts, 12 are named in a booking / outreach / promo file and stay off. The other 19 were held back
only for a DM thread (17) or a bio link to a contact (2): they are now on the page as the first group, no suggestion.
Page = 87 rows: 19 never shown + 1 new + 67 kept in sweep 2. 8 of the 19 have no profile data on disk
(dm____c, jonnyknueppel, linehaetzev, prachtwerkberlin, rapvilleuk, salo.community, suuns_mtl, yuta87).

## Mutuals by year (Amir 11-30: "i wanna see a list of people i follow and follow me by years i will remove some")

- Page: https://claude.ai/artifact/QLQMHbFv1AH67EnMXjZzh7 (private, db `picks`, doc id = IG user id). Source `plans/ig-sweep-3-mutuals-page/index.html`, built by `build_mutuals.py` from `mutuals_template.html`; data in `mutuals.json`.
- 642 mutuals (647 minus 5 protected). Year = when HE followed (10-10 export; tracker for later follows). No suggestions, no pictures, no paid calls.
- NOT wired to a run: `ig_sweep.py` holds anyone found in a follower list (its main guard), so unfollowing mutuals needs its own decision and its own change before any run.
- 11-30 22:53 pictures (Amir: "u can only for 2026 2025 2024"): `get_pics.py --years 2024 2025 2026`, 430 pictures in `pics/`, 5 HikerAPI calls used (ledger claim `ig_sweep3_mutual_pics` stands at the 45 estimate, not settled).

## Mutuals run (Amir 11-30 late: 101 marks, "Yes, from tomorrow", 30 per run)

- `mutual_unfollows.json` = 100 names (figure_section he unfollowed himself). `ig_sweep.py`: only these pass the follows-you guard (`MUTUAL_FILE`, sweep 3 only); all other holds apply.
- Runs: Tue 12-01, Thu 12-03, Sat 12-05 (added 12-03 by Amir, an engine session day; 12-01 was missed), Sun 12-06, Mon 12-07, Tue 12-08, Wed 12-09 (12-07 + 12-09 added 12-06 by Amir, engine session days; 12-05 and 12-06 were missed) (`SWEEP3_DATES`), 16:00-22:00, started by Amir in the chat. Dry run 11-30: 103 on the list, 98 eligible (30/30/30/8), 5 held: dondanielrojo + iamantro (blocked list), perpetual_midnight84 + ragazza_operaia (engine follow that followed back), valhito (HTN send list until 12-21).
- Runbook: `docs/cowork-task-ig-sweep.md`, paragraph "SWEEP 3 MUTUALS" (no abort on "Follows you", no re-follow on "Follow Back" for `mutual` names only).
