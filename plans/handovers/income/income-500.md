# 💶 Income: +500 EUR/month + Gap Radar (handover, 2026-11-05)

Chat: "💶 Income +500 EUR (main)"; continued by the 💶 Income +500 side chat from 2026-11-05 (💶 Income 8 stays with the 💶 Income parent). Goal: +500 EUR/month from something Amir owns, run from here,
passive or few decisions, no client work (music only with proven income). Then grow it.

## Where it stands
- **RESTARTED by Amir 2026-11-06: "move forward and find 500 income as fast as we can".** income-niches tuned
  (new niches + insider words + do-not-repeat list of the 40 checked ideas), run right after the 11-06 radar run.
- (old) PAUSED by Amir (2026-11-05, side chat): income search on hold. No runs, no checks until he restarts it.
  Restart options when he does: tuned income-niches run (~$7, keywords from profile_reviews/income-niches.json),
  or 💶 Income 14 (music income with proof).
- **CORRECTION (side chat, 2026-11-05): the open decisions below were stale.** Both were already done today
  (see `plans/income-500-options-2026-11-05.md`): run 4 = income-niches alone, 492 items, 1 open
  (venue blog generator for wedding photographers, rated B-, Offer 13); landlord deadline calendar deep
  check ($1.13) = weak, dropped. Profile keywords were NOT tuned yet (yield 4 of 21 strong; review in
  `gap_radar/profile_reviews/income-niches.json`).
- **Venue blog idea checked (side chat): dropped.** Vowrio sells the same tool at $29/month (WordPress/Showit
  publish, alt text, vendor credits) and still has no proof that anyone pays for it. The radar's crowding check missed Vowrio.
  **0 vetted income ideas again.**
- **Owned-leverage check (💶 Income 13) done, $0 API:** Telegram alerts rated C (no paid demand found outside
  trading signals, Berlin flats already covered by MietAlert at EUR 4.99); Discogs dropped (ToS bans commercial use
  of Restricted Data, free alerts exist). Details at the end of `plans/income-500-options-2026-11-05.md`.
- **No vetted income idea yet.** 4 radar runs, 40 ideas checked: 0 open, 37 crowded, 3 unclear.
  Broad consumer gaps are always crowded; narrow professional niches are the current bet.
- **Gap Radar built** (`gap_radar/`): collect (Reddit RSS, HN, App Store, Stack Exchange,
  YouTube, GitHub, optional HikerAPI) -> Claude analysis -> crowding check -> report.
  Profile-driven (`gap_radar/profiles/*.json`, or any .json path). Quality check
  (`profile_check.py`, `lint` command). 83 tests pass.
- Profiles: income-gaps, income-niches; Inch of Shadow x6 (producer-tools, song-ideas,
  brand-marketing, ig-hooks, music-seo, scene-outreach); Gero x3 (closed, on demand only);
  Life x7 in apartmentcode (not merged, see below).
- Claude spend Nov: ~$36.1 USD of the $200 credit (ledger 2026-11-05 06:33; Anthropic bills in USD) (build days; Amir OK with it).

## 💶 Income 5: weekly radar (side chat, 2026-11-05, commits 052b6ba + 5282305)
- Built, NOT activated. `gap_radar/schedule.py` (+ `schedule.json`, status "default, Amir confirms"):
  weekly = 6 Inch of Shadow profiles + money-back; monthly = 4 Life profiles + crowding checks (first
  week of the month only); income profiles paused; Gero + trip-prep/doctors on demand. Life paths are
  skipped while their files are missing.
- Spend guard: refuses to run while `radar_cap_usd_month` or `ios_reserve_usd_month` is null. Skips a
  profile whose estimate would cross the radar cap, or would push the month total into the Inch of Shadow
  reserve (limit is LIMIT_USD = $150 in claude_api.py). HikerAPI already only gets the leftover of 300/day; all profiles have max_calls 0.
- Measured (ledger + reports, $0): analysis $0.30-1.04/run, crowding $5.6-7.2/run (~$0.65/idea);
  crowding = $32.7 of the $36.1 November spend. Value so far: 5 product runs, 0 vetted ideas; 5 of the 6
  Inch of Shadow profiles have never run, so their value is unknown.
- Default plan cost (my estimate, conservative $1.10/analysis): first week ~$20, other weeks ~$7.70
  = ~$43/month. Amir picks both caps.
- launchd: `gap_radar/launchd/com.inchofshadow.gap-radar.plist.draft` (Sun 05:00), install steps inside.
- Expansion ideas: `plans/radar-expansion-ideas-2026-11-05.md` (8 ideas, none built).
- RM pages: Amir 11-05 "no pages need for now", then "Remove /radar": removed in 5282305
  No Income page in RM. Reports stay as .md files in gap_radar/reports/.
- Caps SET by Amir 2026-11-05/06: radar_cap_usd_month 70 (5ef51ed), ios_reserve_usd_month 80 (329767e).
  With the $150 limit, the radar stops at whichever comes first: $70 radar spend, or a month total of $70.
  Dry run 11-06: every profile in the plan passes (radar $36.12 spent this month). Plist still NOT installed.
- LIVE since 2026-11-06: installed + loaded by the 💶 Income parent on Amir's yes
  (~/Library/LaunchAgents/com.inchofshadow.gap-radar.plist, Sun 05:00, python3.9, log docs/reports/gap-radar-launchd.log).
- Correction to the "~$20 first-week run on 8 Nov": 8 Nov is day 8, so it is a WEEKLY run (7 profiles, no
  competitor checks, ~$7.70 estimate). The first monthly run (+4 Life profiles + producer-tools competitor
  check, ~$20) is Sun 6 Dec. November gets no monthly run.
- 2026-11-06 evening, Amir: "make first calls tonight ... then delay the sunday one". Guard added (6347541):
  gap_radar/schedule_state.json records the last run; the job waits while it is < 5 days old (--force overrides).
  Manual run started 11-06 (counts as November's monthly run, est. ~$20); Sunday 8 Nov will skip; next run Sun 15 Nov.
- 2026-11-06 ~03:00 first real test (Amir via the 💶 Income parent: more tonight, several categories, up to the $70 cap):
  - Two monthly runs overlapped by mistake: the parent's (02:50, log gap-radar-manual-2026-11-06.log) and mine
    (03:07, log gap-radar-launchd.log). I stopped mine. Waste: about $8-10 (a second producer-tools analysis and
    competitor check, plus a few insight analyses; reports with T0350/T03xx stamps are the duplicates).
  - New profile income-trades (8a339ce): trades + regulated professions, do-not-repeat list. income-gaps stays paused.
  - Chain (log docs/reports/gap-radar-income-2026-11-06.log): after the parent's run ends -> income-niches -> income-trades,
    each only if it fits the cap (estimate $9.10 each incl. competitor check). A run past $70 waits for Amir's yes.
  - Morning: open ideas get my own manual competitor check; only those that pass are shown to Amir.
- RESULT of the 11-06 night test: 0 vetted ideas; 1 candidate (set bridge for live sets, B-, feasibility test next);
  overlap cost $9.43; income-trades waits for a cap raise (~$9.10). Details: end of income-500-options-2026-11-05.md.
- Set bridge feasibility (11-06): desk check done; 5-minute hands-on test for Amir in plans/set-bridge/FEASIBILITY.md
  (does a second app keep playing through a Live set load on the Fireface?). Decides B- vs C.
- Set bridge DROPPED by Amir (11-06, "nah sounds bad"). No test, no prototype. Files in plans/set-bridge/ kept as notes.
- Idea 3 (scene finds into outreach): scene-outreach runs on 8 Nov anyway, so option A needs no extra run.
  Still open for Amir: what happens with the names (candidates file reviewed in chat, or handed to Booking).
- Open for Amir: weekly list still marked "default, Amir confirms" in schedule.json.

## Decisions made (Amir, 2026-11-05)
- Show only vetted ideas; failed checks go to the notes file, never pitched.
- HikerAPI: IG agent automation first; radar only uses the leftover of 300/day.
- Gero lane closed: profiles on demand only. Focus: Inch of Shadow radar + +500 EUR.
- Claude credit OK for our own product (Credit Terms ban only reselling credits).
- Heavy spend fine during build days; before weekly runs: measure, then spend rules with him.
- Life lane searches German + English with synonyms; reports in English.
- No stop-words list; vinyl is not his world (removed from brand profile).
- Autopilot: chain radar tickets myself; still ask for ideas, spend rules, schedules.
- Ticket summaries: What / Why / Serves / Result / Next, short with emojis.

## Open decisions (Amir)
1. Next income step: deeper check on "landlord deadline calendar" (unclear, ~$1 USD) or
   re-run income-niches alone with tuned keywords (~$7 USD; first run got only 262 posts).
2. Merge Life lane: add one line (`radar/reports/`) to apartmentcode `.gitignore`
   (his uncommitted flat-bot edits are in that file) and merge the rest?
3. Spend rules + weekly coverage (💶 Income 5) after measuring.

## Side chats: what is merged
| Chat | Work | Merged here? |
|---|---|---|
| GR-02 crowding (deleted) | `crowding.py` | yes (ff180a5) |
| GR-04 sources (deleted by Amir) | `sources_extra.py` | yes (ff180a5) |
| GR-03 Inch of Shadow (deleted) | profile engine + 6 profiles | yes (8a7b57e) |
| GR-07 Gero (deleted) | 3 profiles; note in `/Users/amir/Desktop/Gero/gap-radar-reports/` | yes (aa2fc16) |
| **Radar · Life (GR-08)**, live | 7 profiles + README + test | **NO**: only on `refs/heads/claude/radar-life-02d979` in apartmentcode (e07515c) |

Leftover merged branches in this repo (safe to delete): `claude/gap-radar-profiles-ffbe27`,
`claude/gap-radar-gero-fcc8d8`.

## Key files
- `plans/income-500-options-2026-11-05.md`: every offer checked, dropped ideas, owned leverage, credit terms
- `plans/income-500-new-chat-prompt.md`: brief for a fresh chat
- `gap_radar/USES.md`: radar uses per lane
- `gap_radar/reports/` (income runs), `gap_radar/reports/income-niches/`, `gap_radar/profile_reviews/`
- `stats_snapshots/claude_spend.json`: spend ledger (by tool)

## Tickets touched
💶 Income 1 done · 2 done · 3 done · 4 done · 5 approved (P1) · 6 proposed · 7 done (lane closed)
· 8 waiting (merge) · 9 proposed · 10 done

## Proposed new +500 tickets (none exist yet)
- 💶 Income 11: re-run income-niches alone (no Reddit clash), tuned keywords. P1.
- 💶 Income 12: deep check of the "unclear" ideas (landlord deadline calendar; German version?). P2.
- 💶 Income 13: owned-leverage check: Telegram alert engine + Stars subscriptions, Discogs price
  data. Evidence of paid demand first. P2.
- 💶 Income 14: music income with proof: Symphonic label account for other artists, only with
  real income examples. P3.

## Ticket updates (for the System chat to merge)
- 💶 Income 5: status done; note "weekly radar live 2026-11-06 (launchd Sun 05:00, caps 70 radar / 80 Inch of Shadow reserve; schedule 052b6ba, caps 5ef51ed + 329767e). RM /radar page dropped on Amir's word (removed 5282305). First run 8 Nov (weekly), first monthly run 6 Dec."
- 💶 Income 11 + 14: status parked, note "income search paused by Amir 2026-11-05".
- (superseded) income profiles are out of the weekly run by default while the search is paused (schedule.json "paused").
- 💶 Income 13: done (Telegram C, Discogs dropped; notes in income-500-options-2026-11-05.md).
- 💶 Income 12: done (deep check landlord calendar, $1.13, weak, dropped; deepcheck-landlord-calendar.json).
- 💶 Income 11: run alone done (run 4, 2026-11-05T0619, 492 items, 1 open = venue blog). Keyword tuning not done; keep open only if Amir wants a tuned run.
- 💶 Income 11-14: already present in tickets.json as proposed (checked 2026-11-05), nothing to add.
- GR-08 / 💶 Income 8: status `waiting`, blocked_on "merge into apartmentcode: .gitignore clash
  with Amir's uncommitted edits". Note: done in e07515c on refs/heads/claude/radar-life-02d979;
  engine loads profiles by path (Inchofshadowcode 0a17f9c). (Already written to tickets.json
  before this housekeeping message.)
- GR-10 / 💶 Income 10: add note "stop-words list built and removed on Amir's 'no'; vinyl removed
  from brand-marketing (b82ef3e)".
- GR-09 / 💶 Income 9: consider moving to 🎧 Booking (DJ gig + festival calls).
- Add 💶 Income 11-14 above as proposed.

### Priority fields (💶 Income parent chat, 2026-11-05, per AREAS.md "Priority")
Open tickets only (12 + 13 are done above; 8 is done, see `radar-life.md`). 1 now, cap 3.
- 💶 Income 5: bucket now · who claude · label "Radar weekly run" · next_step "measure cost + value per profile from the build-day runs, then spend rules for Amir's yes" · chrome false
- 💶 Income 11: bucket next · who amir · label "Radar niche re-run" · next_step "Amir: tuned-keyword re-run (~$7) yes or close" · chrome false
- 💶 Income 14: bucket parked · who claude · label "Symphonic label income" · next_step "find real income examples before anything else" · chrome false
- 💶 Income 9: bucket parked · who amir · label "Festival calls radar" · next_step "Amir: move to 🎧 Booking or keep" · chrome false
- 💶 Income 6: bucket parked · who amir · label "Reddit API access" · next_step "Amir files the request only if the radar needs Reddit comments" · chrome true

### 💶 Income GR-10 "Gap radar fix" (2026-11-06, ticket from ⚙️ System)
- Old plist header, recorded before the change (~/Library/LaunchAgents/com.inchofshadow.gap-radar.plist, lines 3-8):
  "DRAFT, NOT INSTALLED (Income 5, 2026-11-05). Weekly Gap Radar, Sunday 05:00 (no IG session that day).
   Install only on Amir's yes to the spend rules: 1. set radar_cap_usd_month + ios_reserve_usd_month in
   gap_radar/schedule.json 2. cp this file to ~/Library/LaunchAgents/... 3. launchctl load ...
   Remove: launchctl unload that file, then delete it."
- Done 2026-11-06:
  - plist header now says INSTALLED 2026-11-05, with the caps and the stop command (plutil OK; comment only, no reload).
  - gap_radar.py Reddit: back-off on 429 is 60s, then 180s, then the sub is skipped with a reason.
    Two subs in a row still 429 = the rest of Reddit is skipped for that run, with the list and the reason (GR-06).
    Error lines are short now (no long URLs).
  - Tested offline with mocked requests ($0, no network). schedule.py --dry-run OK: 0 calls, radar $63.77 of $70.
  - Backup of the old gap_radar.py was in the scratchpad (wiped on reboot); the old code is in git history.
- Ticket update for ⚙️ System: 💶 Income GR-10 = done.

## Perplexity as a cheaper crowding check (2026-11-06): PARKED, future option
- Idea: run the crowding check (about 90% of radar spend, about $0.65-0.80 per idea) through Perplexity's Agent API (POST https://api.perplexity.ai/v1/agent, web_search tool). Hypothesis: a few cents per idea, so 10-30x more ideas per cap. Their docs show no fixed per-search price; one example shows $0.0025 per search.
- No connector exists in the directory; it needs an API key (console.perplexity.ai/project/keys, pay-as-you-go).
- Test kit ready, not run: gap_radar/perplexity_test.py (same rules + URL vetting as crowding.py, stops at $1). Test set = producer-tools/2026-11-06T0320.json (10 ideas, Claude check cost $8.19). Run: add PERPLEXITY_API_KEY to .env, then python3 gap_radar/perplexity_test.py.
- Amir: "skip for now, an option for the future". Do not raise it again unless he asks.
- 2026-11-06: Premiere versioning panel DROPPED after own check (details in plans/income-500-options-2026-11-05.md). Night-test list closed; only set bridge (B-) stays.

### Brief v4 (Amir, 2026-11-08)
- Main lane: "learn then build". Amir and Claude learn a field together (~2 weeks, maybe more), then build our own
  asset that earns passive income. Ideas are judged on: can we learn it in ~2 weeks, can we build it together, does it earn without clients.
- Side lane: remote work-from-home jobs are now in scope too (trigger: Citizen Café Hebrew teacher post, 20-25 h/week on Zoom).
  Amir applies himself; Claude only finds and checks the fit.
- Radar today only hunts "people asking for a tool" (most crowded signal). Other paths proposed, not built yet:
  money already moving, search demand, new rules/deadlines, language gap, unmonetized assets.
- 11-08: Amir picked the App factory (ASO) as the first "learn then build" path. Plan v1: plans/app-factory/PLAN.md
  (week 1 learn ASO $0, week 2 find 3 keywords, week 3 build app #1). Fable gate pending.
- 11-09: Amir: WAIT. App factory is NOT decided ("we still not sure about it"). No ticket, no week 1. PLAN.md stays a draft.
- 11-11: Radar launchd exit 78 fixed by ⚙️ System. launchd couldn't open the log in docs/reports/; the log now lives at
  ~/Library/Logs/InchOfShadow/gap-radar-launchd.log. Verified: exit 0, 0 profiles, no spend. November cap is used up ($70.54 of $70),
  so profiles are blocked until 12-01 unless Amir raises the cap.
- 11-16: Income Map page published (https://claude.ai/artifact/WMKM6SsiFbU7pJWQQYQ4Rp, source plans/income-overview/index.html).
  First real remote-job search done ($0, web only): plans/income-jobs-2026-11-16.md. 6 open (Citizen Café, 2 Mercor pools good fit;
  Mercor German + TransPerfect SEO only with native German; Alignerr unverified), 5 closed.
- 11-16: Income Ideas Board published (https://claude.ai/artifact/HYBBXcGdjNU5MKL8G4uCde, source plans/income-ideas/index.html).
  104 cards, one per idea: 15 offers, 4 owned levers, 50 radar ideas (6 income runs, duplicates merged, + set bridge/Overbridge),
  15 quick checks, 4 first-round no's, 16 jobs. 25 open/live/parked/on hold, 79 dropped. Each card has a V tick saved in the
  artifact db, collection `ticks` (doc id = card id, {v, at}; only the owner can write). Read his ticks: ArtifactData list `ticks`.
  Unclear radar ideas never checked by hand: r17 statement aggregator, r40 party list/conflict check, r43 nonprofit policy manual.
  No "his friend" source found in the files; Citizen Café is marked "🙋 Your find". radar-expansion-ideas are radar features, not income ideas: not on the board.

### Ticket updates (Income Ideas Board, 11-16)
- New 💶 Income ticket: "Income Ideas Board" · status done · who claude · note "page live, ticks in db `ticks`; read them back before the next idea review".
- 11-16: board v3 adds "📡 Where Gap Radar helped" (top of page): 60 income ideas from 6 runs, 3 "open", 0 survived;
  Inch of Shadow insight reports (11-06) + Life radar: no use found in any file yet. Nov spend $70.65, crowding $62.22 (88%), from stats_snapshots/claude_spend.json.
- 11-16: Amir ticked 7 ideas to keep (l3 Discogs, o3 footage to AI, o3b music to AI, o13 venue blog, q4 grant radar, q11 Claude Code skills,
  q14 darkwave sample packs) and said delete the rest (jobs stay). Board v4 shows only those 7 + jobs; the other 81 stay in the md files.
  Backup of v3 page: scratchpad only (wiped on reboot); the full list is in this file's sources.
- 11-16: Amir asked to use the radar reports for the Half the Night tags. That is 🎵 Release work: brief at plans/handovers/release/htn-tags-from-radar-brief.md.

### Ticket updates (11-16, second batch)
- New 🎵 Release ticket: "HTN tags from radar words" · bucket now · who claude · next_step "side chat under 🎵 Release runs the brief; Symphonic edits by 2026-11-20".

## Income +500 chat: lessons before delete (2026-11-16)
**What this chat did**
- Built 💶 Income 5: weekly radar schedule (schedule.py, caps 70/80, 5-day guard, monthly crowding), tests, plist draft; live since 11-06.
- Built then removed RM /radar on Amir's word (5282305). Expansion ideas file (8 ideas).
- Checks that dropped ideas: venue blog, owned-leverage, Premiere versioning panel; night test (income-niches tuned + new income-trades profile).
- Set bridge: found as B-, feasibility kit made (plans/set-bridge/FEASIBILITY.md + local test wav).
- Perplexity as a cheaper crowding check: test kit (gap_radar/perplexity_test.py), parked by Amir.
- income-trades run 11-07 (cap moved to $80 for it, on Amir's yes).

**Mistakes and what to do next time**
- Handover was stale (said "0 open"); fix = read the options file + reports on disk before reporting status.
- Duplicate monthly run overlapped the parent's: $9.43 wasted. Fix = check pgrep + the ledger before any paid run, one radar run at a time.
- Wrong commit hash in a recap. Fix = copy the hash from git log output, never type it.
- Tried to `git add` a gitignored wav. Fix = check .gitignore for binaries; say "local only".
- Raising the radar cap to $80 also cut the Inch of Shadow reserve ($150 - $80 < $80). Fix = say that side effect in the question, before the yes.
- Dropped ideas on "crowded" alone; brief v4 (11-08) makes crowding minus points, not a veto.

**Still open (not elsewhere in this file or the options file)**
- income-trades results (11-07, report gap_radar/reports/income-trades/2026-11-07.md, log docs/reports/gap-radar-income-trades-2026-11-07.log) are not recorded in the options file: 8 crowded, 2 unclear (paralegal party list + conflict check; nonprofit policy manual builder). Amir said stop before own checks. Not rescored on the v4 questions.
- Report files above are uncommitted.
- Security note (not Income): archive/si-discovery/fetch_youtube_subs.py writes the YouTube token without 0600 permissions; flagged for ⚙️ System, untouched.

## v4 score of Amir's 7 kept ideas (2026-11-16, $0, from the notes on disk only)
Scale: learn in ~2 weeks 0-2 · build together 0-2 · earns without clients 0-2 · money proof 0-2 · crowding minus 0 to -2.
| Idea | Learn | Build | No clients | Proof | Crowd | Total |
|---|---|---|---|---|---|---|
| Claude Code skills (q11) | 2 | 2 | 2 | 1 (paid ones 5-15 EUR) | -1 | 6 |
| Raw footage to AI (o3) | 2 | 1 (Amir films) | 2 | 1 (Troveo, $1-4/min) | 0 | 6, one-off 200-800 EUR only |
| Music to AI, LANDR (o3b) | 2 | 0 | 2 | 1 | 0 | 5, ~$110 for 11 tracks |
| Darkwave sample packs (q14) | 1 | 1 | 2 | 0 (no income data) | -1 | 3 |
| Venue blog generator (o13) | 2 | 2 | 2 | 0 (Vowrio has no payers yet) | -2 | 4 |
| Grant radar for artists (q4) | 2 | 2 | 1 | 0 | -1 | 4 |
| Discogs price data (l3) | 2 | 2 | 0 (ToS) | 0 | -1 | 3 |
Best monthly lane = Claude Code skills; none reaches 500/month alone on the 11-05 data. Next = a fresh $0 web check of the skills market (data is from 11-05).
- 11-16: LANDR Fair Trade AI PARKED on Amir's word ("lets remember this one"): his idea = AI-built tracks from his own sounds, ~6/day. $5 advance per approved track (paid back out of the pool), store release via LANDR needed. Open questions + facts: memory landr-fair-trade-ai-idea.md. Next: Mercor applications.
- 11-16: Mercor apply pack written: plans/income-jobs-mercor-apply.md (both pools, CV = Music and Audio PDF from the CV chat). Amir applies himself.
- 11-17 (💶 parent): crypto/Web3 job search with the new CV. Open: Monetaz (full-time, exclusive), Blockstream content (partial fit). Closed: Vultisig, Gyld (part-time shape), AtlasOra, Yeah! Global. Kraken OUT (no Germany). Notes in plans/income-jobs-2026-11-16.md; Income Map v5.

### Track 3 "build & sell" (side chat, 2026-11-17, $0 API, web search only)
- File: plans/income-track3-build-sell-2026-11.md (inventory, ranked list with proof, notes, 9 pitch targets + 1 draft).
- Ranked: 1 KSK application builder (6, no tool found, humans paid "a few hundred euros", RDG/Smartlaw line to check)
  · 2 music skills pack (6) · 3 release asset exporter in the browser (6) · 4 Chrome ext paid tier (6) · 5 Framer music templates (5, best money proof).
- Blocks found: Gero code = NDA/IP (know-how only); sample library = 3rd-party sounds, no resale.
- Nothing built, bought or signed up for. Pitch draft waits for Amir's approval in the main chat.

### Ticket updates (Track 3, 11-17)
- New 💶 Income ticket: "Track 3 build & sell research" · status done · who claude · note "plans/income-track3-build-sell-2026-11.md".
- Proposed 💶 Income ticket: "KSK builder: learn week" · bucket next · who amir · next_step "Amir picks A (KSK), B (skills + exporter) or C (pitches)".

## AI YouTube channel / AI digital products on IG: reality check (⚙️ System chat, 2026-11-28, $0, web search only)
- Amir asked if the "Claude runs a YouTube channel / sells a digital product on IG" posts are real and how long to money.
- YouTube: AI and faceless are allowed; mass-produced, templated channels lose monetization ("inauthentic content", renamed 07-2025, split into 3 types 07-2026, judged per channel). Creators report a demonetization wave 2026-11-16..23 hitting AI/faceless channels (self-reports, YouTube silent as of 11-24). A June 2026 report says recommendations favour a real face.
- Time: monetized at about month 6-12; first months $50-500; long-form RPM ~$2-15, Shorts ~$0.02-0.10 per 1,000 views. All blog/vendor numbers, no audited case found; the loudest "results" come from course sellers.
- IG digital products: Stan says only 14% of creators earn from digital products; median Stan creator under $300/month (third-party estimate).
- Verdict given: real but slow, not passive; our best form = Offer 7 (media machine with Amir as the human) + one own product. Waiting on Amir's pick.
- 11-28, Amir: "you got it completely wrong". Any product, not only his own skills ("even just like shoes"); income as soon as possible. Fast paths checked ($0, web): TikTok Shop affiliate DE (500 followers in Germany, 18+, age check; first order weeks; commission set by the seller, ~10-25% quoted, unverified); YouTube Shopping affiliate DE (live 2026-09-03, 10 retailers, needs YPP = slow); Amazon PartnerNet (no follower minimum for links, 3 sales in 180 days, 1-8%). Pick given: TikTok Shop affiliate on a new niche account. Waiting on Amir.

## Faceless AI YouTube + GitHub repos check (💶 parent, 2026-12-05, $0: web search + public GitHub API)
- YouTube's own policy page (support.google.com/youtube/answer/1311392, read 12-05): AI is not banned. Not monetized: "mass-produced, generic, repetitive, or manipulative" content, incl. AI made "with generic or unoriginal templates"; AI personas as experts on health/legal/finance/politics. Judged per channel (reviewers sample top + newest videos).
- Repos (GitHub API 12-05): kaomei/stickman-video-director 9,994 stars, MIT, active (pushed 12-04), 10 open issues = real tool. cporter202/automate-faceless-content 3,374 (a guide/list, not checked inside). hassancs91/claude-faceless-shorts-creator 429 (Remotion + ElevenLabs). yashaiguy-dev/faceless-youtube-agents 41, dead since 04-30. Most others 2-13 stars. Code not read or run; stars prove interest, not income.
- Income proof: none found. Only blog/vendor claims; one self-report of $895 from 12 videos in ~2 years. Nov 16-23 demonetization wave = creator self-reports only.
- Verdict given: the tools are real, the "runs all day and pays" claim is not shown; exactly the templated output these repos make is what the policy demonetizes. We already own a stronger video machine (HyperFrames). Waiting on Amir.

## Income ideas round 2 (side chat, 2026-12-06, $0: web search only)
- File: plans/income-ideas-round2-2026-12.md. 14 new candidates checked and ranked (speed, money, hours, cost, risk, proof, crowd).
- Top: 1 expert network calls (GLG/AlphaSights/Guidepoint/Third Bridge; 9; expert fee $200-500 per call, one first-hand report $250/h x 2-3 h/month)
  · 2 bank account bonuses stacked (9, one-off; ~872 EUR on offer in Dec 2026, deadlines 12-15 to 2027-02-14)
  · 3 paid B2B research studies (Respondent, 9) · 4 clipping pay-per-view (Content Rewards, 7) · 5 tariff affiliate + own commission (7) · 6 ElevenLabs voice library (7).
- Weak, in the notes: crowdtesting, Prolific, refer-a-friend, Flippa buy (~11-13k EUR capital for 500/month), VG Wort (12.55 EUR/text/year), TikTok Creator Rewards, Adobe Stock AI, Algora bounties.
- Not checked yet: crypto affiliate programs (MiCA), print on demand, domain flipping, high-CPA SaaS affiliates.
- Shown to Amir: idea 1 only. Nothing signed up for, bought, built or sent. No downloads kept.

### Ticket updates (round 2, 12-06)
- New 💶 Income ticket: "Income ideas round 2" · status done · who claude · note "plans/income-ideas-round2-2026-12.md".
- Proposed 💶 Income ticket: "Expert network profiles" · bucket next · who amir · next_step "Amir: yes/no; if yes Claude drafts the topic lines from the CV, Amir signs up himself (GLG first)".

## KSK builder: learn week part 1 (side chat, 2026-12-09, $0, web search + official KSK site as text)
- Amir picked A (KSK learn week). File: plans/ksk-builder/LEARN-week1.md.
- Found: still no paid KSK tool or template (EN or DE); free English guides are strong traffic rivals; forms German only, signed return by post only;
  insured shrinking 191,099 (2024) -> 183,383 (2026); ~14,475 applications/yr (2023, secondary). Rescore 6 -> 5.
- Legal: Smartlaw allows a fixed form-filler; no "you qualify" verdicts and no AI Widerspruch in v1; lawyer check before launch.
- Open: search volume (Amir's keyword tool), the real Fragebogen PDF (download needs Amir's yes), non-German share, lawyer cost.
- Nothing built, downloaded, bought or sent.

### Ticket updates (KSK learn, 12-09)
- 💶 Income "KSK builder: learn week": bucket now · who amir · next_step "Amir: OK to download the 2 official KSK PDFs + run keyword volumes; then go/no-go".

## KSK builder: go / no-go report (side chat, 2026-12-09, $0, web + KSK site + law texts)
- File: plans/ksk-builder-report-2026-12.md (9 parts: product, demand, competition, legal, SEO, build, money, risks, verdict).
- Verdict: go only if a 2-week demand test passes; no-go as the fastest route to +500 EUR/month. Middle case ~170 EUR/month at month 6, ~390 at month 12; start costs ~700-1,850 EUR + Gewerbe.
- New facts: questionnaire = 10 pages, 28 questions (version 08.2025), max 30 proof pages, post only; starters among insured 4,642; Kulturspace 60-790 EUR; § 10 RDG puts personal KSK advice with lawyers/Rentenberater; first application not yet online, most other KSK forms are (BundID).
- The 2 official KSK PDFs were fetched as scratch, read as text, moved to the Trash (task brief allowed scratch downloads).
- Open with Amir: is he in the KSK, VAT status, residence permit scope, Impressum address; keyword volumes from his tool.
- Nothing built, bought, registered or signed up for. Fable gate pending (Opus to read the report).

### Ticket updates (KSK report, 12-09)
- New 💶 Income ticket: "KSK builder go/no-go report" · status done · who claude · note "plans/ksk-builder-report-2026-12.md".
- 💶 Income "KSK builder: learn week": next_step "Amir: read the verdict; yes/no to the 2-week landing page test; answer the 4 questions".
