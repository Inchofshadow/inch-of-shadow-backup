# ⚙️ System · six-month plan (side chat, started 2026-12-07)

## State (2026-12-14, draft 7)

- **Draft 7 is published (2026-12-14, page version 1797210167-8674), written by Fable on Amir's "ok so
  update the plan first". Not gate-read yet: Opus reads it before it counts as ready.** Changes
  against draft 6: Steady = 3 singles, then an EP with the 3 plus 1 new song, album later with the 4
  unreleased songs (Amir's idea of 12 Dec, checked 13 Dec, needs 4 single-type songs; before: 5
  singles plus an EP); call 14 read; "An EP or an album?"; "Which song comes first" (sort into single
  songs and album songs); neighbourhood of five names and a playlist list per single; money decision
  (test budget read, Musicboard Berlin); call 15 note on a clip test; T31 card field; Half the Night
  lines now past tense. Ids and option texts unchanged. No new tickets on the page.
- Draft 6 (2026-12-10, updated 13 Dec by the Fable gate) is the state described below.

- **Draft 6 is published (2026-12-10): the content of draft 4 in a short high-level layout, plus the
  fixes of the Opus read of that layout (approve with fixes; 4 must and 11 of 12 should applied).
  The gate is passed.** Draft 4 = draft 3 plus the fixes of the first Opus read.
- Amir, 2026-12-10, on draft 4 (he pasted ticket T14 as the example): "that section is example cause
  also others are too detailed for now, we need to keep it at high level, the doc is still too long
  and i still dont understand the big phases and where are the big decision taken".
- Draft 5 answers that: one road (3 phases, 5 steps: Prepare, Warm, Heat, First song, Rhythm), under
  each step the big decisions taken there (13: 6 are calls 13, 15, 9, 14, 3, 2 with options; 7 are
  decided in the work, e.g. the order of the weekly content, first and second single, the release date), then the work in seven lines (the
  streams). Tickets, the 9 smaller calls, year, week, council and the rest sit in one closed fold.
  Visible words on the page: about 740 (draft 4: about 2,900).
- Amir's brief (2026-12-08, his words): the plan "updates what we had" and enters "the songs era and
  the one we will stay from now on and forever". Phases; the first is called **Transformation**; KPIs
  in parallel; Instagram content "slowly and slowly"; what he must shoot; where images, ideas, the
  archive and the tools come in; one name for both lanes; an artifact and a ticket system.
- His second message (2026-12-08): Transformation = weekly content from about January that "will heat
  before the release", the release is "the official switch". The singles are not chosen, he wants help
  with first and second. He wants "a BIG system" that guides content weekly and daily, research on
  how many songs a year are possible and add-on releases (plus EP, album), flexible, "the maximum
  effort we can put". He introduces the songs "when the time comes". Use the council skill. Page:
  ticket system up front, "save text".
- Page db on 2026-12-10: call 1 answered "Triggers only". No other call and no ticket answered.

## Files

| File | What |
|---|---|
| `plans/strategy/six-month-plan/plan.json` | **The only file to edit.** `road` (steps + big decisions), `streams` (the seven work lines), phases, year, week, council, tickets, calls, detail blocks |
| `plans/strategy/six-month-plan/build.py` | `python3 plans/strategy/six-month-plan/build.py` writes the page and the text file from plan.json |
| `plans/strategy/six-month-plan/template.html` | Page shell (brand colours M2, Marcellus + Jost). Order: band, road with decisions, the work in seven lines, one closed fold with all detail |
| `plans/strategy/six-month-plan/index.html` | Built page, published as the artifact |
| `plans/strategy/six-months-2026-12.md` | Built text version. Do not edit by hand |
| `plans/strategy/six-month-plan/council-2026-12-08.md` | Council transcript (question, 5 advisors, 5 reviews, verdict) |
| `plans/strategy/research-release-year-2026-12-08.md` | Release-year research (releases per year, versions, EP and album, which song first) |
| `plans/strategy/six-month-plan-facts-2026-12.md` | Facts sheet (Opus-gated 12-07), the base of the plan |
| `plans/strategy/gates/2026-12-08-six-month-plan.md` | Opus verdict on draft 1 (approve with fixes, 18 applied) |
| `plans/strategy/gates/2026-12-08-six-month-plan-draft3.md` | Opus verdict on draft 3 (approve with fixes, 20 applied) |
| `plans/strategy/gates/2026-12-10-six-month-plan-draft5.md` | Opus verdict on the short layout (approve with fixes, 15 of 16 applied) |

`plans/strategy/next-six-months.md` (the September plan) is untouched; marking it as replaced needs
Amir's yes (ticket T1). `docs/brand/positioning.md` PUBLIC STATUS still says the switch comes about
2 months before the first song; his 12-08 word makes release day the switch. The release guide for the songs (section 7) ties
pitches to the switch. The plan now reads: the switch is the public one on release day, private
pitches go out in the 8 weeks. Both files were edited on 2026-12-08 with his yes ("Yes, edit both").
`docs/brand/proof.md` (Identity) was edited the same day with his yes.
Still on the old wording, not edited (dated records): the career strategy (section 0, point 6),
`research-pitch-2026-11-05.md`, `research-content-language-2026-11-05.md`.

## The page

- Private artifact "Songs Era Plan": https://claude.ai/artifact/8YtM4Dhx9sJy98E4xxkFK9
  (slug `3d23aba2-de24-47f7-8a69-d7bcf7c92edc`). Capabilities: db, user. Live version after draft 4:
  `get_artifact` gives it.
- Republish: build, then `publish_files` with the slug and the live version (`get_artifact`).
- Amir's answers live in the page db:
  - collection `ticks`, doc id = ticket id (`T1` to `T36`, without `T8` and `T33`), body `{verdict: "yes" | "no" | "", note, at}`
  - collection `calls`, doc id = call id (`1` to `15`), body `{verdict: <option text> | "", note, at}`
  - Read with `db_list`. Keep ticket ids and option texts stable, or the saved answers are orphaned.
- Page check: the built-in browser pane renders this local file unreliably. Use the local Python
  Playwright (`.venv/bin/python`, file URL, 375 px) and Trash the screenshots after.

## The plan in ten lines

1. Three phases, moved by triggers: 1 Transformation (now until the first song is out; stages
   Prepare in December, Warm from January, Heat = the 8 dated weeks from a finished master),
   2 First song (release day to day 28 and the first-song review), 3 Rhythm.
2. Release day of the first song is the official switch: the public one (bios, profile). Private
   pitches go out in the 8 weeks; teaser and pre-save follow call 15.
3. Only the checkpoints carry dates: 14 Dec, 21 Dec, 8 Jan, 1 Feb, 1 Mar, 31 Mar, 3 May, 31 May 2027.
4. Warm stage on Instagram: the catalogue stills, hands and process, the face into the lens. No song
   is announced. Sung clips before release = call 15.
5. Release year at three speeds (4 weeks is OUR spacing rule, Spotify allows more): Light 3 singles,
   Steady 5, Maximum up to 13 (the 8 songs give 8),
   Maximum only with two finished masters waiting. Table of add-on release types. Speed = call 14.
6. The content week: one filming block, three pieces, a Monday week sheet, a daily card, a Sunday
   read. Size of the build = call 13 (ticket T25 shows options first).
7. Songs stream: T31 one card per song (opens only when Amir says so), T32 first and second single
   decision sheet (an outside ear is an optional line on it). The system never asks about the songs or dates them.
8. Five small shoots A to E; the catalogue has 489 photos, 1 marked used.
9. One name on both lanes holds; lane marks as before.
10. Numbers run in parallel; in Transformation the lead number is views per follower against 0.77x.

## Council (llm-council, 2026-12-08)

- Verdict: three speeds with triggers; the song closest to done goes first; January runs on the
  photo backlog and process; sung clips only in the 8 dated weeks; the agents build the system.
- NOT taken over (it breaks the rule that the system never chases the songs): "rough vocal on all 8
  songs this week", "outside vocal help if no vocal by end of February", "vocal hours booked first".
  Also not followed: "no alternate versions" (he asked for add-ons, so they stay as options).
- The question given to the council carried two wrong lines (0.77 as the best reel; 1 photo posted).
  Noted on the page and on top of the transcript. Shown on the page as the
  council's view only.
- The council saw the framed question only, no files.

## Agents (2026-12-08; usage after all runs: 26% weekly all models, 37% Fable weekly)

- Called: ig-expert, Explore, web-search-agent (one name), Opus gate reader (drafts 1 and 3),
  web-search-agent second run (release year), council = 5 advisors + 5 reviewers + 1 chairman.
- Not called: promotion-expert (comes in at the 8 dated weeks), sc-expert (automation is standing).
- The web sources of both research runs were not re-opened by this chat.

## Ticket updates (for ⚙️ System; nothing was written to tickets.json)

- The 35 proposed tickets are in `plan.json` under `tickets`, grouped by `stream`, without board
  numbers. Number and add only the ones Amir keeps (page db, collection `ticks`).
- Proposed moves on existing tickets, each needs Amir's yes (plan.json, `touched`):
  - 🎬 Socials 30: merge into the ramp. 🎬 Socials 34 and 48: fold into 🎬 Socials 50 (approved).
  - ⚙️ System 16 (logo mark): move up. 🎵 Release 19: close.
  - 🎵 Release 5, 6, 10, 4: wait on calls 2, 3, 4.
  - Unchanged: 🎬 Socials 31, 33, 40; ⚙️ System 24, 29, 33, 34, 35; 🎵 Release 3, 21.
- Added 2026-12-12 (Amir: "it still need to be a ticket"): T37 Symphonic set-up for the songs (🎵 Release,
  before the first single goes to Symphonic). Overlaps board 🎬 Socials 35 (S9, "SC included distribution vs
  Symphonic for the songs") and pairs with T35 (one support ticket).
- Proposed 2026-12-12 by the label research session (local_acad4ade), from the growth roadmap, all
  🎵 Release, 🎃, ⏭️ next, not on the plan page yet: songs radio and press list; song-lane curator route
  check (overlaps 🎵 Release 3, parked for seed artists); Berlin live and support-slot list. They belong
  to the parked growth-roadmap decision, so Amir decides them when he opens it.
- Gate: research-labels-signing-2026-12.md and research-growth-routes-2026-12.md still need the Fable read
  before they count as ready. Same session is now checking music-marketing creators' Spotify tips against
  official sources (first result: no official save-rate or popularity threshold exists).
  Done (commit da7559c): 16 creator tips checked; FALSE: save-rate/popularity thresholds, "saves worth 3x",
  pre-saves boost the algorithm. Those claims sit as fact in the electronic-era guides:
  inch-of-shadow-release-guide.md (lines ~125, 242, 252, 272, 287-289) and inch-of-shadow-marketing-guide.md
  (lines ~53-59, 223, 589). Fix = mark them refuted, Amir's yes first (his files).
  Done 12-12 (Amir "Yes, mark them"): 7 notes in the release guide, 4 in the marketing guide, text kept.

## Fable gate, 2026-12-13 (Amir: "review what we did for now with fable")

- Verdict file: `plans/strategy/gates/2026-12-13-research-and-plan-updates.md`. Approve with fixes.
- Fixed: wording in the four research files (81% sample size, "warm/curator lane", ESNS date, Countdown,
  labels summary 3 and 7, case-table note), two missed REFUTED lines in the release guide, stale lines on
  the plan page (north star note, three Warm decisions, EP or album, call 3 read, T31 song card).
- Told to Amir as corrections: R. Missing did not use the mix model; the album needs unreleased songs,
  not more songs; "strongest song first" has no evidence.
- Open, his decisions: the yardstick for the money rule (Fable: a small fixed test on single 1, then
  compare with own songs), which song first, the release model (his idea = Steady with the EP earlier),
  Fritz Unsigned rule check, Musicboard Berlin funding.
- The four research files now count as gate-read.

## Notes from Amir, to keep (not work orders yet)

- 2026-12-12, goals and a label: "we need to set some goals and KPIs". From the electronic era he
  learned it is very hard to reach a big audience, especially on Spotify, without a major label
  behind him: "we need that major label will sign me". He wants a plan for it, maybe mapping labels
  across Germany, Europe, LA and NYC; he does not know how signing works in the indie scene. Same
  day: "i know we still not work on the plan, im just still have some notes that pop up".
  On file, checked 12-12: the plan's open call 3 (labels first or self-release, Warm step) and call 7
  (which numbers lead); ticket T4 sets the January to May rungs on 8 Jan; `plans/targets.json` has
  rungs only to 31 Dec 2026; our 211 label contacts were built for the electronic lane (Berlin 31,
  London 11, Paris 9, New York 8, Los Angeles 4, none scored); career strategy Goal 4 (one label
  offer by end of 2026) was not met; Half the Night came out 11 Dec on our own label with no offer.
  When it opens: options first (how acts in the scene got signed; a label map for the songs, which
  needs the song cards like the targets research); goals with the T4 rungs on 8 Jan.
- 2026-12-12, his follow-up ("dig everywhere and explain me, then we build the plan around it"):
  research done in a side session, `plans/strategy/research-labels-signing-2026-12.md` (commit eda2017).
  It informs call 3 and the T4 goals. Label map: still after the song cards.
- 2026-12-12, his word on goals: north star 10,000 monthly listeners, no date, counted from the songs
  ("the countdown will start again from the song releases"). On the page: numbers notes, T4 narrowed to
  content numbers, T23 sets the first songs goals, First song step "We watch".
  Asked the same day whether the 0.77x mark and the January Instagram goals start fresh too: "Keep them
  for now" (12-12). They stay until he says otherwise.
- 2026-12-12, growth roadmap: research `plans/strategy/research-growth-routes-2026-12.md` (commit 3ba2acf,
  32 routes, three budgets per single, manager before label). Amir: "i want it in the plan but i also
  wanna work on it and now its not the right time". On the road as a parked decision in Warm, after the
  targets research. Gaps: Reddit for the songs; fresh Instagram and TikTok check for sung songs.

- 2026-12-12, method and genre: "we also need to understand our methodology for work, how i submit to
  u first a single... my darkwave style is not pure darkwave and postpunk is not really post punk
  guitar on 145 bpm... thats also a big issue... how u will know exactly to target my audience".
  Answered in chat: targeting from references per song, not from genre names; the song card (T31) is
  the intake; the market's own data after the first release corrects it. Not built yet.
  Correction, same day: "145 bpm postpunk guitars" was only an example of a tag, NOT a song he has.
  His point: his songs are blends he cannot tag ("lets say my song got 30% post punk vibe"); he needs a
  way to explain the blend properly. Proposed intake: a blend card per song, ingredients with a rough
  share each, one reference per ingredient. Not built yet.
  Same day he added: he will give the lyrics and describe each song, so the card also feeds content
  ideas per song (shoots, reels, visuals). Song card = blend + references + lyrics + his description.
  Lyrics stay private working text; anything public about a song's meaning is his call (voice.md).

- 2026-12-12, first single: he does not know which song should be first and is open to making one or two
  songs aimed at certain playlists; he wants official (Spotify editorial) playlists to listen to and judge
  by ear, not a song-card job. Research running in local_62df8ab2 (playlist listening list + tick page).
  Main references "for now": R. Missing and Crystal Castles (The Cure = broad background only).

- 2026-12-12, singles or album: he is not sure singles suit him, some songs are not single-type, he may
  make an album. Research `plans/strategy/research-singles-vs-album-2026-12.md` (commit ef219b2): mix model
  as HYPOTHESIS (2 or 3 single-type songs first, then an album holding the rest unreleased, with a focus
  track). Would change the plan's `year` section (Maximum = 8 singles leaves the album no new song). Not
  applied; his call. Fable gate pending.
- 2026-12-16, his words: "release the tracks with no vocals/leads instead" (said with "pause", a random idea).
  On file: the plan's release-types table says Instrumental gets no Release Radar slot (vendor claim, not
  Spotify). Linked: the playlist chat read in his notes (17 Dec) that witch house lists carry little singing
  and he thought of sending something without vocals there; Release 30 (Slowed + Reverb) is the other
  alternate-version idea. Nothing started.

## Parked: targets and playlists research (Amir, 2026-12-11)

- He asked to adapt the Instagram and SoundCloud sessions to the songs ("get the right targets") and
  to research how to get into Spotify playlists; he would even make a song for the right playlist.
- Same day he parked it: the reference names in positioning.md are big; "first i need to describe u
  some of the songs". Crystal Castles fits some songs for sure, R. Missing too. He is not sure this
  is the moment for the research.
- So: no research ran. It opens after his song cards (ticket T31), with references per song.
- On the road since 12-11 (his "Yes, add it"): Warm step, after "Which song comes first", as a parked
  decision without options. Not a ticket yet.
- Already on file, checked 12-11: Instagram seeds are electronic-scene (28, refreshed 11-29); on 11-06
  he approved "SoundCloud seeds stay electronic" (his 12-11 message reopens that); curator list
  🎵 Release 3 waits for seed artists (216 curators, 51 to 60 fit the songs, 3 with a checked free route).
- Planned shape when it opens: Instagram Brain + SoundCloud Brain + web research, read-only, cost yes
  first; this chat never touches session code, the Instagram chat and the SoundCloud hub apply.

## Follow-ups noticed (not done, outside this task)

- The brand skill (`.claude/skills/brand/SKILL.md`) says the shoot catalogue holds 204 edits;
  `shoot-catalogue.json` holds 489 (204 outdoor + 285 indoor).
- `stats_snapshots/gates/` still does not exist (no November freeze).

## Next

1. Read Amir's ticks and calls from the page db, then hand the kept tickets to ⚙️ System.

## Check of Amir's release idea, 2026-12-13
- Amir asked whether his idea (3 singles, then an EP with the 3 plus 1 new song, album later) is worth it before it goes into the plan.
- Checked against our research and three Spotify pages: worth it if 4 of the 8 songs are single-type. Detail: `plans/strategy/research-singles-vs-album-2026-12.md` section 6.
- NOT written into plan.json yet. It waits for his yes.

## From the research side chat, 13 to 14 Dec (Amir asked it to send these; notes, not work orders)

Files (checked on disk 2026-12-14): `plans/strategy/research-artist-paths-2026-12.md` (R. Missing, Crystal Castles, k0d4m4, echo angel), gate `plans/strategy/gates/2026-12-14-artist-paths.md` (Fable: approve with fixes, applied, 1f13566), `docs/brand/positioning.md` neighbourhood now R. Missing, The Cure, Crystal Castles, Ruby Haunt, The Radio Dept., "not final" (79cdeb9).

What Amir said there (his words, as that chat reported them; not decisions):
- He would be happy to sit among R. Missing, The Radio Dept. and Ruby Haunt; The Cure is "the godfather for all"; "nothing is final and each song is a bit different"; Ruby Haunt is "a good reference but still not enough".
- He has guitar songs; some have a witch house vibe, some do not (one pool, not two worlds). "Some of my songs can be called dream pop."
- One guitar song is close to Sunny Day Real Estate "Pillars": deep, sad lyrics; he is not sure it can be a single and does not want to promote it for a month.
- He has poppy, catchy songs and wondered whether to save them; he finds it hard to decide which song goes first.
- Collabs: nobody among his Berlin friends fits the new phase; phantom_head is a "maybe". His vocals are sung with lyrics, not chopped.
- Playlists: a list per single, from playlists that hold R. Missing OR Ruby Haunt or other neighbourhood names, by which way the single leans.

What touches this plan (my reading, nothing applied):
- Section 6 of the singles research (3 singles, then an EP with 1 new song) needs 4 single-type songs. His "Pillars"-type song is a candidate for the album side, the catchy songs for the singles side. He sorts by ear.
- R. Missing's December collection albums added new songs (2 in Dec 2026) and Crystal Castles' debut was earlier singles plus 3 new: both collect released songs and add new ones, the same shape as his EP and album idea. REPORTED in the artist paths file.
- A clip test of songs would be the public start of the songs line. That is call 15 on the page ("When may sung clips of the first song go out?"), so no test before he answers it.
- The existing playlist listening list ranks by R. Missing and Crystal Castles only; a per-single list with Ruby Haunt and The Radio Dept. is a new job, not started.

Ticket ideas from that chat (for ⚙️ System; proposals only):
- 🎵 Release, 🙋 Amir: sort the songs by ear (which pool, single-type or not).
- 🎵 Release, 🎃 Claude: playlist list per single (playlists holding R. Missing, Ruby Haunt or other neighbourhood names).
- 🎵 Release, 🎃 Claude, after the first single is out: remix or collab swap partners of our size.
- 🎬 Socials, 🎃 Claude: clip test design, only after call 15 is answered.

## From the artist references side chat, 14 Dec, second message (notes, not work orders)

- `docs/brand/positioning.md`, section "Influences" (e77b044): guitar references for making the guitar songs, quick notes and not pinned taste rules: The Cure, Ruby Haunt, Sunny Day Real Estate ("Pillars", for one song), Acid Ghost (sound only), Deftones (the soft songs only). Not names for bios. The neighbourhood line (five names) is unchanged, so the plan page needs no change.
- Acid Ghost is in `plans/strategy/research-artist-paths-2026-12.md` section 5 (590ab30) with a warning about public misconduct accusations (REPORTED via search, not judged by us). Written rule there: his name stays out of our pitches and public copy unless Amir decides otherwise. For this plan: he is not a playlist seed or pitch reference.
- Amir's read, supported by that research: Acid Ghost's route is a 2015 story, not a model for 2026. What carries over: one person at home on his own release name can reach that size without a label.
- Shadow Archive R-026 (Acid Ghost's profile picture as a look reference) sits uncommitted next to another chat's R-025 in `docs/brand/shadow-archive/`. Not mine; for ⚙️ System or the owning chat.
- Collab partner ticket idea moves to "next, after the first single is out" (already listed that way above).
- Still open and his: which song goes first, and when the songs line goes public (call 15).

## Rule from Amir, 2026-12-14 (via the artist references chat): tag sources

- Memory `tag-source-labels.md`: every genre or style word for an artist or a song says whose tag it is: our tag (Amir's words or Claude's wording), Spotify tag (only what Spotify itself shows), or another named database. Unknown = "Spotify tag: not known".
- Reported by that chat: Spotify's API no longer returns genres, followers or popularity for artists, so a Spotify tag can only come from Spotify's own pages. With ⚙️ System as a ticket idea.
- For this plan: any genre word written into the plan, a song card (T31 blend parts are our tags) or a playlist list gets its source. Checked 14 Dec: the plan text file has one genre mention, "a post-punk and darkwave playlist under Discovered on", which already names its source (a Spotify signal, not a tag). Nothing to relabel.

## Overnight runs started 2026-12-14 (Amir: "Yes, start both")

- Playlist chat (local_62df8ab2): the Ruby Haunt and The Radio Dept. side of the listening list, route first, side tags on the phone page. Brief sent, turn started.
- Artist references chat (local_acad4ade): paths of Ruby Haunt and The Radio Dept. in the artist paths file, plus two checks: Musicboard Berlin 2027 dates and rules, and the real Fritz "Unsigned" rule. Brief sent, turn started.
- Both: public pages only, text only, no API, nobody contacted, tag-source rule, local commits. Each result needs a second-model read. When they report: check the files and commits before telling Amir; then the plan decision "Who do we target, and which playlists" and the money decision (Musicboard, Fritz) may need a line each.

## Overnight runs: results, 2026-12-14 (files and commits checked on disk)

- Playlist chat, commit 81fd05e: the Ruby Haunt side is in `plans/strategy/playlist-listening-list-2026-12.md` (Table E, plus Table F witch house) and on the phone page: 62 rows, 33 with a way in, 18 without, 11 by contact; sides rm 28, cc 10, rh 9, all 8, rm+cc 4, rm+rh 3 (counted from the page source). Its report also carries own-playlist work (proposal, network plan) that Amir runs in that chat; not part of this plan. That chat is waiting for Amir.
- Artist references chat, commit 4c8098d: Ruby Haunt (album first, about one a year, self-released) and The Radio Dept. (single, EP, then album; the rights lesson: own the recordings and license them) are sections 6 and 7 of `plans/strategy/research-artist-paths-2026-12.md`, with a closing block on the release order: small releases first and the album later has two old examples and one current one; the sample supports no rule.
- Musicboard Berlin, in `plans/strategy/research-labels-signing-2026-12.md` (OFFICIAL, own pages): scholarship ask 5,000 to 10,000 euro, project uses include production, video and promotion, three mp3s (demos allowed), main residence registered in Berlin; expected deadline 1 March 2027, not published yet. Support tour up to 3,500 euro with a confirmed opening slot, 3 dates outside Berlin.
- Fritz "Unsigned" corrected in `plans/strategy/research-growth-routes-2026-12.md` route 13: Sunday 20:00 to 22:00; "no contract yet", music "not to be found in the shop"; the song limit and the small-label question stay unanswered (upload page was down).
- Plan page updated (version 1797222651-0bf4, still draft 7): the playlist line now says three sides, 62 playlists, 33 with a way in; the money line carries the Musicboard scholarship with 📅 1 Mar 2027 expected.
- None of it is read by a second model yet (all written by Fable): Opus reads draft 7 and these research additions.
- Ticket idea for ⚙️ System: 💶 Income or 🎵 Release, 🎃 Claude then 🙋 Amir: Musicboard Berlin scholarship, decide whether to apply; 📅 1 Mar 2027 expected. Needs his registration status (his own knowledge) and three mp3s (demos allowed).

## Opus gate, 2026-12-16 (Amir switched to Opus)

- Draft 7 and the overnight research read: approve with fixes, all applied. File: `plans/strategy/gates/2026-12-16-draft7-and-overnight-research.md`. Page version 1797380500-c74f (status "Draft 7 · 16 Dec 2026").
- Told to Amir wrongly before and corrected: The Radio Dept. is not "the same shape" as his plan (their first EP was four demo songs, not a collection); Ruby Haunt "album first" is not certain; the EP gives the same pitches as a fourth single, not more.
- Open and his: Musicboard scholarship (expected 📅 1 Mar 2027); Light vs Steady now differ by one song; which song first.


- 2026-12-16, added by the ⚙️ System chat on Amir's word in the Half the Night EP chat ("msg system to tick this in the six month plan"): new ticket row T38 "YouTube channel finder for the songs" (🎵 Release, stream year, phase 1; already on the board as 🎵 Release 28; planned, not built or run). Only plan.json changed, then build.py. Page version 1797394160-eff1. No other row, id or option text touched. Not gate-read (one row).

- 2026-12-16, added by the ⚙️ System chat on Amir's "Yes, add it": the neighbourhood line on the plan now ends with Sidewalks and Skeletons (his reference of 16 Dec, already in docs/brand/positioning.md, commit 6d73652; Spotify tag: not known). Only plan.json changed, then build.py. Page version 1797425539-1e3f. Not gate-read (one name).

- 2026-12-16, added by the ⚙️ System chat: the neighbourhood line on the plan now also names WEB (Amir's reference of 16 Dec, his "Add and check" in the playlist chat; Spotify artist id 2P64joyhsQaekrBR6LZRQ3; in docs/brand/positioning.md too). Done to keep the page in step with positioning.md after his "Yes, add it" for Sidewalks and Skeletons; he was not asked again for this name. Page version 1797430445-dc6a. Not gate-read (one name).
