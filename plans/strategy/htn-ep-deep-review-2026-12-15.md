# Half the Night EP: deep review (2026-12-15)

Asked by Amir: conclusions from the whole EP run (art, socials, automation, his decisions, Claude's
decisions) and ideas for the song period. Written by Fable from the files, not from memory.
Sources: `plans/handovers/release/half-the-night-ep.md`, `htn-cover.md`, `half-the-night-cover-v2.md`,
`handovers/socials/htn-ep-content.md`, `htn-trials-posting-pack.md`, `ig-agent.md`, `sc-agent.md`,
`handovers/booking/htn-dj-promo.md`, `htn-curators.md`, `plans/htn-dj-wave-2026-12-14.md`,
`plans/ig-content-performance-log.md`, `stats_snapshots/` (daily), git log.
Hypotheses are marked [H]. Second-model read: Opus, 2026-12-15 (see the end). Not read: Bandcamp sales (by hand only), reel insights after 12-11 (phone only).

## Framing (Amir, 2026-12-16)
This EP was planned as a QUIET release, and these numbers are the standard for a quiet release, not the ceiling.
The songs will get the full push. Read every number below as the quiet-release baseline to beat.
Not collected: Instagram story stats for the release stories (release day, 13 Dec, Ballacid 15 Dec).

## 0. Correction first
The post-mortem said Ballacid uploaded "without a pitch". Wrong. On 12-09 Amir himself DMed
@balla_zoltan asking for the EP on the channel, with the private link, and sent him the first Bandcamp
code (`ig-agent.md` 12-09, `htn-dj-promo.md` code log). It was his idea, outside the plan. Fixed in
`release-lessons.md`.

## 1. The numbers (5 Nov to 15 Dec, daily snapshots)

| | 5 Nov | 11 Dec (release) | 15 Dec | Change |
|---|---|---|---|---|
| SoundCloud followers / following | 473 / 445 | 620 / 422 | 652 / 394 | +179 (+38%), ratio 1.06 -> 1.65 |
| Instagram followers / following | 971 / 973 | 1,062 / 866 | 1,078 / 831 | +107 (+11%), ratio 1.00 -> 1.30 |
| YouTube subscribers | 5 | 6 | 6 | +1 |
| Spotify listeners, 28 days | | | 166 | -17.8% during release month |

- Followers per day, 5 weeks before release vs 4 days after: SoundCloud 4.1 -> 8.0, Instagram 2.5 -> 4.0.
- EP after 4 days: SoundCloud Half the Night 161 plays, Pinocchio 85. Own YouTube 87 and 29 views.
  Ballacid's uploads after 1 day: Pinocchio 285, Half the Night 144. Spotify release: 14 streams by 12-14.
- Trial reels: 7 posted, 14 to 160 views each, skip 72.4% to 100%, average watch 1 to 2.6 s.
  Saves, sends, follows: 0 on all seven. The bar (skip under 65%) was not met; the old baseline was 75.5%.
- Instagram, last 30 days: 378 profile visits, 2 link taps. Smart link day 2: 27 visits, 8 clicks.
- Bandcamp listening party: 55 fans invited, 0 RSVPs, cancelled.
- Outreach: about 80 labels reached 13-14 Nov (email + Bandcamp forms; `htn-dj-promo.md`), 1 reply on file (Deep In Dis, "will have a listen"), no offer.
  About 60 personal DMs to DJs, hosts, friends, producers [estimate, counted from prose logs]: at least 17 named replies, 1 playlist
  promise (Indie Dance Collective), 1 mix promise (TheTallMan), 1 channel upload (Ballacid), 1 gig lead
  (Ubre Blanca, Berlin, April). 3 curators reached of 19 in the lane.
- Work volume: 442 commits since 28 Oct name this EP (1,165 in the whole repo), 39 plan files for this EP, about 15 chats.

## 2. What actually moved things
1. **The automation built the audience** [H, strong]. SoundCloud +38% and Instagram +11% in six weeks;
   Instagram following fell 973 -> 831 while followers rose, 196 follows were sent in 30 days, and the content
   brought 0 follows (`ig-profile-link-path-2026-12-15.md`). The daily rate roughly doubled after release,
   but the SoundCloud pool fix and release raise came the same week, so release and automation cannot be
   separated.
2. **Personal messages from Amir.** About 1 in 4 answered [estimate]; label mail about 1 in 80.
3. **Tastemakers with their own audience.** One Ballacid upload beat his own YouTube channel 3 to 1 in a day.
4. **His late ideas.** Ballacid, Indie Dance Collective, the SoundCloud inbox round on release day,
   stories shared from the Spotify and SoundCloud apps, Bandcamp codes as a thank-you. None were in
   Claude's plan; they produced most of the named results.

## 3. What took the most work and returned the least
1. **Animated-cover reels.** About ten rebuild rounds on 8 Dec, 7 trials, zero saves, sends or follows.
   All seven were the cover moving, with no person in them. Our own files already said the opposite:
   memory `content-philosophy-process-over-product`, `content-language-evidence-2026-11` (17 profiles:
   face and hands into the lens), and The Deceiver lesson "the ceiling is the hook". Also: 14 to 160 views
   per trial is too few to rank music moments; the 72% vs 85% gap is one reel, not a finding.
2. **The label round.** 11-10 decision: "no general label push, exceptions only". By 11-14 about 80
   labels reached. Cost: SoundCloud kept private and stripped, the Symphonic takedown question, four batches of
   drafts and voice passes. Return: no offer.
3. **The cover and its tools.** Four directions (cut-paper, Polish, Burton, noir), an effects wall built in
   the Release Manager, 104 playground files. The final was his own Canva version. The vinyl frame: four
   rounds, then blocked by store rules and parked.
4. **Dates and add-ons.** Date moved twice, listening party built then cancelled, Premieres scheduled then
   cancelled, Spotify pitch with no result.
5. **Show hosts.** His rule 11-13: people who play it get it two weeks before. They were postponed three
   times (13 Nov, 25 Nov, 1 Dec) and went out on release day (plays push round 2) or later (Sharlese, Michèl
   on 15 Dec). So no host had it early.

## 4. Socials automation: findings
- It is the growth engine (section 2), and it ran almost fully apart from the release.
- `scene_intelligence/release_context.json` still has `slug: null` (cleared 08-15). The handover note of
  11-06 said to set it by hand and add the campaign to `promotion_log.json`, "or the IG promo lane stays off". Neither was done. [H] The Instagram promo
  lane was off for the whole campaign.
- 179 new SoundCloud followers and 107 new Instagram followers arrived in the six weeks before and
  around release. Nothing told them a release was coming or out, except the public posts.
- The best release-day automation step was manual: 14 SoundCloud inbox messages on Amir's idea.
- Chrome is one shared browser: the 12-09 Instagram session did 0 clicks (another chat held Chrome),
  sweep runs 12-05 to 12-09 were missed, and release work had to fit around session hours.
- The follow pools ran thin in release week (Instagram vetted pool 21 to 24 under the 30 line; SoundCloud
  63% rejects on 12-14, fixed 12-14).

## 5. Amir's decisions: the patterns
1. **His fast version wins.** His 5-second prompt beat the long prompts; his Canva cover was the final;
   his raw screenshot beat four built story versions; he rewrites many DMs in the box (final texts are often
   not on file, so how many replies followed his edits cannot be counted).
2. **His taste filter is consistent:** shorter, warmer, no name-dropping, no genre words, no selling,
   only people he follows. These are now rules, but each was learned by a rejected draft.
3. **He decides on the day.** Reel hour changed twice (09:03 -> 18:30 -> 15:00), session hour twice, Premiere and party
   cancelled in the last days. It worked because he was present all day; it does not scale to a release
   where he is in the studio.
4. **Scope grows mid-run** (labels 7 -> about 80, curators Pinocchio -> both, plays push pulled forward).
   Each step was reasonable; together they filled the weeks before release with outreach to people
   who do not answer.
5. **Visual loops near deadlines.** Cover, vinyl mark and trials each ran many rounds until "not satisfied
   but we need to move on".
6. **He asked the right question late:** "we need to bring much more plays" at 16:18 on release day.
   That question belongs in week one of the plan.

## 6. Claude's decisions: the patterns
1. **Old notes trusted over the live state.** Curses, Italo Brutalo, Lady Starlight, Kat Richmond, Allan's
   handle, the "Groover" route, Michèl's thread. Each was caught by Amir or by a live read, late.
2. **More versions instead of one question.** Story v1 to v4, vinyl rounds, trial rounds. After two misses
   the right move is to ask what is off, or ask him for a rough version first.
3. **Claims without a source.** "Without a pitch" (today), "upload the square cover", "Beatport and
   Traxsource when live", "Groover". Small each time, but he acts on them.
4. **Tasks finished, outcome not owned.** Every ticket closed, but no one held the question "what brings
   listeners". Claude did not object when the content went against our own evidence or when the label
   list grew past the decision.
5. **No measurement loop.** `promotion_log.json` and `dj_promo_targets.json` hold zero entries for this
   EP; `outcomes` in the release file was empty until today. About 170 messages and their replies live only
   in prose logs, so the next release cannot ask "who answered last time".
6. **Amir as the message bus.** Approvals relayed between chats were blocked by the permission check;
   packs had to be pointed at by hand; three stale ticket rows on release day.

## 7. What the system (LLM) should learn
1. **Live before draft, as a script, not a habit:** for each recipient, read the live thread, check he
   follows them, check the handle exists; refuse to draft without the three results.
2. **Every "sent" writes one structured line** (who, channel, text style, date) and every reply updates it.
   One people file, used by Release, Booking and Socials.
3. **A claim he will act on carries its source in the sentence**, or is marked as a guess.
4. **Two misses on a visual = stop and ask.** And start from his rough version when he has one.
5. **Check our own evidence before building content,** and say so when a plan goes against it.
6. **The release plan starts from one question:** where do the first 500 listeners come from, by channel,
   with a number per channel. Tasks follow from that.
7. **A review investigates before it concludes.** The first post-mortem today was a summary of the
   handover. Numbers, all areas, both people's decisions, then lessons.

## 8. Ideas for the song period
1. **People on screen, tested early.** Face, hands, voice, the room at Ambertone. Trials start four to six
   weeks before the first single, one change per trial, read only above a few hundred views.
2. **Tastemakers first.** For the songs lane: YouTube uploaders and pages already found on 12-09 and set
   aside as "songs lane" (Yami Spechie; Disco Goth turned out to be a paid Groover playlist, and Cypress has no
   way in), Nocturnazine, the darkwave curators with a checked route (Casket Cassette). Full list with routes:
   `tastemaker-list-2026-12.md` (🎵 Release 27). Private link and a Bandcamp code two weeks before.
3. **The warm list is the asset.** About 60 people now have a fresh, friendly thread. Each song goes to
   them first, in the style that worked, with what they said last time in front of us.
4. **Tie the automation to the release** (tickets for the Instagram and SoundCloud chats, his yes first):
   set the release slug; make the SoundCloud inbox round a standard day-one step; a welcome line to
   new followers in release week is his call.
5. **Fix the path from profile to music** before the first song: 378 visits, 2 taps.
6. **Singles suit this.** Each single = one small cycle (2 weeks before: tastemakers and hosts; day one:
   warm list and inbox; day 2 and 14: numbers). Eight songs = eight tries to improve, not one big launch.
7. **Leave out by default:** listening party, Premiere, mass label mail for a self-release, building around
   the Spotify pitch, many versions of one picture.
8. **Fewer chats per release:** one master, one workbench. Approvals happen where the work is.
9. **Freeze rules:** date fixed five weeks out with the distributor cut-off; cover and any mark before
   submit; on release day only his "out on Instagram = out everywhere" moment.

## 9. Proposed tickets (not created; the System chat writes tickets.json)
- ⚙️ System · People file + send/reply logging (one structured line per send).
- ⚙️ System · Pre-draft check script (live thread, follows, handle).
- 🎬 Socials · Release slug + day-one inbox round as standard steps (Instagram and SoundCloud chats).
- 🎬 Socials · Profile-to-link path: why 378 visits give 2 taps.
- 🎵 Release · Song-era tastemaker list with checked routes (YouTube uploaders, pages, curators).
- 🎬 Socials · People-on-screen trial plan for the first single.

## 10. Worked -> upgrade, worked less -> change (both lanes; Amir 12-15)

### What worked, and the upgrade
| Worked | Upgrade for next time | Electronic lane | Songs lane |
|---|---|---|---|
| YouTube channel upload (Ballacid, pitched by Amir 12-09) | A standing YouTube curator list with checked routes; pitch 2 weeks before with private link + Bandcamp code; thank-you story when it goes up | Dope Disko, Electro Empire, Future Funk (suggestions only); Acidalia and Electronic Love Collective have no stated way in (`tastemaker-list-2026-12.md`) | David Dean Burkhart, Side-Line, Release Magazine (free, checked 12-15); Yami Spechie ❓ |
| Short warm DMs with his edit (about 1 in 4 replied) | One saved template + the people file; drafts start from the last thread state, so one pass and no re-pastes | The ~60 warm threads from this EP | Same people get the first single; add song-lane DJs and hosts |
| Automation growth (SoundCloud +38%, Instagram +11%) | Tie it to the release: slug set, day-one inbox round standard, pools refilled the week before | Keep as is | Check the targeting fits the songs audience before the first single [H: today's pools are built on electronic seeds] |
| Release-day run (quiet flip 14:00, out on Instagram = out everywhere) | One fixed run sheet from the 12-11 decision log; no Premiere, no party | Same sheet | Same sheet |
| Warm curators (Allan, Pilatus, Antoine, Indie Dance Collective) | Curator list built and route-checked 4 weeks before; keep the 4 warm ones | These 4 first | Casket Cassette + darkwave lists; new checks needed |
| Bandcamp codes as a thank-you | Code offered in the first message to anyone who plays or uploads | Same | Same |
| Stories from real moments (Ballacid screenshot, app shares) | Plan stories as reactions to real events, his screenshot + one line | Same | Same, plus studio moments |

### What worked less, and the change
| Worked less | Change |
|---|---|
| Animated-cover trial reels (0 saves, sends, follows) | People on screen; fewer trials with more views each; one change per trial |
| ~80 labels reached (no offer) | Self-release = no label round. Songs: a short list of labels that fit, demos before a release date exists |
| Spotify pitch | Send it, plan nothing on it |
| Cover rounds and tool building | Start from his rough version; two misses = ask; store rules checked first |
| Show hosts postponed to release day | Send date fixed when the date is fixed, two weeks before, not moved |
| Profile to link (378 visits, 2 taps) | Fix the path before the first single |
| Many chats, relayed approvals | One master + one workbench per release |
| No structured log of sends and replies | One line per send, written the moment he says "sent" |

## Opus read (2026-12-15)
Checked against the files: the follower table and per-day rates, Ballacid views (his 12-15 screenshot),
378 visits / 2 taps (Insights 12-14), Indie Dance Collective reply (12-13), Ubre Blanca April lead,
14 SoundCloud inbox messages, the slug note, Casket Cassette in our archive. Fixed: label count (about 80,
not 100), commit count (442 name the EP), reel hour changed twice not three times, show hosts partly after
release, the "every reply had his edit" claim removed (not countable), automation-as-engine marked [H]
because the SoundCloud pool fix and release raise fell in the same week. DM and reply counts marked as
estimates. The conclusions and the song-era ideas stand.
