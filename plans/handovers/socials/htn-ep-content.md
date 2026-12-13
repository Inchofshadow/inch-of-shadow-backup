# 🎬 Socials: Half the Night EP content run-up

Chat: HTN EP content (side chat of the main EP chat). Started 2026-11-10.

## Where things stand
- 12-08 ~20:45: ✅ F approved -> all 7 trials approved and ticked (A2, B1, C, D, E, F, G). Files final; answered the Instagram chat's questions via the main chat (stale to-phone copy of F must be refreshed by whoever made it; push frame-0 bottom fade is the normal cover look, not the fog bug).
- 12-08 ~20:30: E ticked by Amir. F switched to the G move on his pick (same path renders/trials/t9-htn-acid-hook.mp4, scan clean). C, E, F, G = same video, only music differs. Pack file + page updated; F posts Wed 10:00, path unchanged.
- 12-08: page ticks ✅ = A2, C, D (his own), B1 + G (set by me from chat). E and F not ticked (no explicit OK after the fog fix).
- 12-08 ~20:00: fog fix (bottom fade #foot only comes in as a pull-back lands: sstep(.82,1,e)); E now = G's video (C move) on the Half the Night drop (Amir). Re-rendered E, F, A2, B1, D, same paths, scan clean. On Amir's ask, sent the posting pack to the main chat (local_6b849ff0) to relay to the Socials/Instagram chat.
- 12-08 night: posting pack for the Instagram chat = plans/handovers/socials/htn-trials-posting-pack.md (also on the plan page): 7 trials Tue-Thu, drops+hooks first (Amir: main tracks), each judged at its own 24 h mark in % / per-1,000 rates; winner = lowest skip rate, tie = sends per 1,000; bar = skip < 65%; winner shared Fri afternoon. The Instagram chat is not a linked session, so Amir points it at the pack file.
- 12-08 night: all 6 music moments now have a reel. New (cut_trials.py 4 + build_t7.py t9-*): E t9-htn-drop (A2 move, store preview 2:59), F t9-htn-acid-hook (B1 move, 3:46), G t9-pin-drop (C move, store preview 4:48). Scan clean, on the page. Amir asked "can we start post?": advised yes, start the 4 now as trials with the full-volume renders, compare all at equal hours live; captions still need his OK in the main chat. I never post.
- 12-08 night: ✅ 4 REELS PICKED (B1 "not satisfied but we need to move on"). Full-volume finals, 1080x1920 H.264 + AAC, ~7.6 s, in videos/htn-ep/renders/trials/: t7-a2-htn-early-groove.mp4 (A2, Half the Night), t8b1-htn-rolling-arp.mp4 (B1, Half the Night), t7-pin-acid-hook.mp4 (C, Pinocchio), t7-pin-303-leads.mp4 (D, Pinocchio). Not posted, nothing scheduled. Colour samples (red/teal) not chosen. Captions/text line still need his OK in the main chat.
- 12-08 night: B1 "good, start more top of the tree" -> starts on the upper trunk/branches (focus 300,380, cos ease). B2 "finish at top, zoom out a bit on text" -> ends in the top branches, dip param pulls back 38% while the title shows. Both re-rendered, scan clean, on the page. Waits on his pick of B.
- 12-08 night: B options on the page (Amir: "back to previous crane but also show me the three options"): B1 earlier crane starting higher (t8b1), B2 goes in, moon -> down into the trees, title passes mid-way (t8b2), B3 pure rise up the trunk at one size, ends on moon + owl + title (t8b3). All in build_t7.py, renders/trials/t8b*.mp4, scan clean. Waits on his pick.
- 12-08 night: ✅ C APPROVED (renders/trials/t7-pin-acid-hook.mp4). Approved so far: A2, C, D. B: Amir "B and D the same now, B lost his magic" -> B is now a vertical crane from the roots/grass of the big trunk (cos ease, near plane anchored at the bottom), clearly different from D's sideways walk. Waits on his look.
- 12-08 night: ✅ Amir APPROVED A2 (renders/trials/t7-a2-htn-early-groove.mp4) and D (renders/trials/t7-pin-303-leads.mp4). B now opens on the big white tree (he disliked the ground opening). C: +1 s hold on the cover with title (delay 2 beats), -1 s on the moon (move ends at beat 16). Both re-rendered, scan clean, on the page. Masters at full volume are the renders/trials files; page copies are at 20% volume.
- 12-08 night, round 2d: Amir: A2, C good (C slightly improve), B fine; A "completely off" (trees hanging in the air) -> A removed from the page. White tree dots in the sky = ghost of the trees in back.png: back_clean.py now also clears bright specks near trees and everywhere away from the moon (r>290). Ground under the hill = a mirrored copy of hill.png (no seam) over the dark fill. Page: A2, B, C, D + red/teal samples (t7, re-rendered, scan clean).
- 12-08 night, round 2c (t7, scripts/build_t7.py + scripts/back_clean.py): Amir's screenshots = a purple line with grass floating in the sky (A, A2, C) and the floating soft trunks. Cause: back.png still holds a trace of the hill's top edge (pink rim + grass tufts), shown once the hill moves. Fix: assets/layers/back-clean.png (local clear, no AI; back.png untouched) + solid ground under/beside the hill + trees and hill always one plane. Passing trunks only in A. Colour idea answered with 2 samples: A2 + red, C + teal (constant 'color' blend .55; teal greys the moon). Page shows the 7 t7 versions; t5/t6 page files removed (on disk).
- 12-08 late, round 2b (t6, scripts/build_t6.py): Amir: A (t5-htn-early-groove) "really really good", keep it. Floating front trunks look unreal (B worst), C and D (both Pinocchio) feel the same. Built A2 = A without the floating trunks; B = crane up from the hill ground; C = push-in (cover with title -> between the trees -> owl close-up); D = sideways track along the hill on the beat. New ones move hill+trees as one plane (trees never float). Page now: A + A2 + B/C/D t6; t5 B/C/D removed from the artifact (on disk). Page video audio at 20% volume (our review only; posts get full volume).
- 12-08 evening, trial round 2 "through the trees" (t5): Amir on t4 = no storytelling, the camera jumps moon/tree/cover and back, effects blink, bring back the move through the trees (s2) and make it more obvious. Now each reel = ONE continuous pull-back: close in the sky/moon (or low on the hill / in the branches), the trees + hill fly in with depth parallax and blur, soft dark trunks pass right in front of the lens (screen-space copies, fade out as they leave), the full cover opens, title lands once at beat ~12, holds. No cuts/flashes/negative. Builder videos/htn-ep/scripts/build_t5.py (from build_t4), renders renders/trials/t5-*.mp4 (7.57 s, scan clean). On the plan page as "Trial round 2" (t4 files removed from the artifact, kept on disk). Loop seam = a cut from the cover back to the start (intended).

- 2026-12-08 Canvas: Amir picked (via the Uploads chat) "2 and remove the owl" = this chat's Canvas. Built `../videos/htn-ep/renders/canvas-half-the-night-noowl_spotify.mp4` (7.57 s, 1080x1920, no audio, 3.4 MB, seamless loop; piece `pieces/canvas-half-the-night-noowl`). Moon: `scripts/moon_no_owl.py` (local, no AI) keeps the real moon texture (it lives in owl.png around the bird; moon.png is a smeary inpaint) and fills only the bird pixels with patches of that texture -> `assets/layers/moon-noowl.png`. Amir approved ("Yes, send it", 12-08); path sent to the Uploads/banners chat (local_da90e555...), which uploads in S4A.

- 2026-12-08 latest: Amir on the 8-bar round: same out-and-back-to-the-title pattern again and again, needs a pattern break; B's negative opening reads as a bug; too many jumps; "maybe 15 s is long?". Asked my view: 4 bars (his reels held ~6 s at 15 and 19 s). **Rebuilt as 4 bars (~7.6 s)**: `scripts/cut_trials.py 4` (clips t4-*), `scripts/build_t4.py`, renders `../videos/htn-ep/renders/trials/t4-*.mp4`. Each = one continuous eased move (bars 1-2), title ONCE (bar 3), one break (A cut to owl eyes, B stutter pan, C negative burst, D white flash + punch-ins), glide back to frame 0 (seam 1.5-1.8). 3 cuts, no black frames, kick nudge 0.4%. Page section now shows t4 (tick ids `trial-t4-*`; t8 files removed from the page, kept on disk). Rule learned: a smooth move must not cross scale 1.6 (frame-fill clamp switches = jump); burst frames use ceil so they land inside their shot.

- 2026-12-08 later: Amir "the vids are buggy". Verified (frame-diff scan + full-size frames) and fixed in `scripts/build_trials.py`, all 4 re-rendered: (1) the extra red/cyan tree copies (`tr-r`/`tr-c`) doubled the fringe already baked into the cover art, so trees looked broken; removed. Same copies are in `scripts/build.py` (s1-s4) = most likely his s1 "bug under the moon" (not re-rendered, drafts superseded). (2) drift was per shot, so 1-2 beat shots whipped; now per 4 beats. (3) loop jumped (C 67, now 4); last shot static. B keeps its planned negative-to-normal flip at the loop. Lesson: never add anaglyph copies on top of this cover, its trees already carry the fringe.

- 2026-12-08 late: **trial round 1 built** on Amir's "build the trials now": 4 reels, 8 bars each (~15.1/15.2 s), level-up look, `../videos/htn-ep/renders/trials/t8-*.mp4` (1080x1920, -q delivery). Clips `scripts/cut_trials.py` (kick-snapped, `clips/trials.json`), pieces `scripts/build_trials.py`. A htn-early-groove (opens moon), B htn-rolling-arp (opens hill in negative), C pin-acid-hook (opens branches), D pin-303-leads (the liked sample, 8 bars). No text line (needs his OK in main chat); cover title on wide shots from the first reveal. On the plan page top section, tick ids `trial-t8-*`. Page videos now full 1080x1920 (his fullscreen complaint). Still missing: human trace (point 5).

- 2026-12-08 late: Amir answered: every trial gets the level-up; first trials 8 bars (~15 s), 4-bar loop tested later; no filter on his music, use quieter/groovier parts instead. Quiet candidates cut to `../videos/htn-ep/clips/quiet-candidates/`. His pick: "half the night B good" = `htn-early-groove-bar9` (HTN 0:17, 2nd HTN row in chat; read as B). Pinocchio quiet parts: none chosen (stripped groove 1:48 + breakdown 4:21 out). Snap start to first kick before the final cut. Zoom complaint still open (page fullscreen vs owl close-up).

- 2026-12-08 night: **level-up sample built** on Amir's go: `../videos/htn-ep/renders/masters/lv1-pin-303-leads.mp4` (11.43 s, script `scripts/build_level.py`, Pinocchio 303 leads). Owl close-up from frame 0, a new camera framing every bar (owl, branches, reveal, moon, owl, hill, branches, wide, owl), white flash on the bar-3 reveal, negative frames on the kicks of bars 4-5, black frames before some cuts. Draft line "Not every night ends." (NOT approved, main chat). No human trace yet. On the plan page section 5 next to s1, tick id `lvl-sample`.

- 2026-12-08 later: plan page now has ticks (db `ticks`, ids pic-*, mus-*, idea-*, story-*, lvl-sample; `{pick: v|x|null, note, at, by}`). Seeded from chat: pic-s3 x (buggy, dark, amateur), pic-s4 x (waveform), mus-pin-303-leads v (likes the music). Stories now frame by frame (8 frames, words = drafts). Amir agreed: one level-up sample first, then all trials at that level.

- 2026-12-08: goals set (content plan, 90d9e1e): new followers, which music moment, which look, only winners on the grid. Amir does NOT like the waveform idea (s4 dropped for now) and finds the drafts "amateur, expected". Plan page rebuilt as a status board (same link): 4 drafts with sound + his ticks (s1 V, s2 V, no reasons written; s3 none; s4 dropped), the 6 music moments as audio, world ideas (owl alone, moon over real Berlin via Pexels, inside the trees, hands in red light, other paintings), a 6-point level-up list, stories in plain words, the 13-video test plan folded. Waits on Amir: watch + tick, then yes/no on ONE level-up sample. Nothing new rendered.

- 2026-12-07: **IG plan page for release week** (IG agent draft, Amir asked to see it easily): https://claude.ai/artifact/WKuttxtQvgXcKCyRXsgKrj (source `../videos/htn-ep/plan-page/`). 3 trials Mon 12-07 (s1, s2, s4, auto-share off), read Thu 12-10, winner of s1/s2 shared to grid Fri 12-11, s4 to grid Sun 13 with its own cover frame (no moon/owl), optional hands reel 12-15/12-18, about 10 story frames. Open for Amir: all three trials or s1+s2; share winner vs new cut; hands reel yes/no. Nothing posted.

- 2026-12-06: **s1, s2, s4 re-cut and re-rendered on the masters** (main EP chat, for the trial round from Mon 12-07; Amir's ticks: s1 V, s2 V, s3 none, s4 note "signal should be down, it's hiding").
  - New files: `../videos/htn-ep/renders/masters/{s1-moon-pulse,s2-through-trees,s4-acid-line}.mp4` (1080x1920, 30 fps, -q delivery, AAC 48k). 10 Nov drafts stay in `renders/`, draft clips copied to `clips-2026-11-10-drafts/`.
  - Masters = release file `master_file` (24-bit/44.1k, printed 11-10). They are sample-aligned with the draft WAVs (lag 0), so s1/s2 cut points did not move.
  - s4 fixes: the line moved from across the moon down into the dark band under the hill (`LINE_Y = 1560`, amplitude 30+110 instead of 60+200). It now sits in the bottom UI zone of 9:16 (no text, motion only). Start moved 237 ms earlier (183.104 -> 182.867): the analysis bar grid in Pinocchio drifts half a beat by bar 96, so the 10 Nov s4 started on the off-beat bass, not the kick. Override `T0` in `cut_clips.py`.
  - Flag, not fixed: `pin-drop` (s3) opens in a build bar with no kick on frame one (first kick ~0.95 s). Check before s3 is ever re-cut.

- 2026-11-11: **EP SUBMITTED to Symphonic** (Uploads chat): UPC 708208624645, release Fri 2026-12-11. Store/TikTok clip starts: Half the Night 2:59, Pinocchio 4:48. These match our `htn-drop` (2:59.6, bar 95) and `pin-drop` (4:48.6, bar 151) clips, so the release reel (D) can reuse the same moment people hear in the stores. Canvas upload opens once the release shows in Spotify for Artists.

- 2026-11-11: **release moved to Fri 2026-12-11** (Amir, Symphonic chat). Plan dates from trial round 1 on moved +7 days (main EP chat asked): round 1 Wed 11-25 to Fri 11-27, read Mon 11-30, round 2 Tue 12-01 to Wed 12-02, grid share Fri 12-04 (only if a trial beat the bar), release reel Fri 12-11, Pinocchio Sun 12-13, final read Mon 12-21. Grid option A dates follow: cover once on 12-11. No video or draft shows a date on screen.

- 2026-11-10: plan `plans/half-the-night-content-plan.md` approved by Amir ("Yes, build it").
- 2026-11-10: **first build done, waiting on Amir's V/X ticks** on https://claude.ai/artifact/WyaAqzsH5oNjpebKhZ92bo (db collection `ticks`, one doc per item id, `{pick: "v"|"x"|null, note}`).
  - 4 trial-reel styles + 1 Canvas, 1080x1920, `-q delivery`: `../videos/htn-ep/renders/` (s1-moon-pulse, s2-through-trees, s3-cover-builds, s4-acid-line, canvas-half-the-night + `_spotify.mp4` 5.8 MB copy).
  - 2026-11-10 Amir "we need to add pinocchio as well": Pinocchio Canvas added (`canvas-pinocchio` + `_spotify.mp4` 6.1 MB), local, style `canvas2` in build.py (acid line breathing, moon pulse at 126 BPM, all periodic so the loop is seamless). On the picks page.
  - 6 clips, 6 bars each, on the draft WAVs: `../videos/htn-ep/clips/` (+ `clips.json` with bar, start, snap offset).
- The platform-slots chat (🎵 Release 16) made its own Canvas: `Releases/Half the Night EP/Artwork & Designs/Platform sizes/Banners/Spotify_1080x1920_Canvas_8s-loop_Half the Night EP.mp4`, ticked on its own page. Only one goes to Spotify; Amir's tick decides.

- 2026-11-10 grid question (Amir): the grid must not show the same cover several times. Option B (three different paintings: b1/b2/c1 from `artwork/edits/htn-noir/campaign/`) previewed on his real grid: `../videos/htn-ep/analysis/grid-option-B.jpg` (script `scripts/grid_preview.py`). Amir: "still don't know, need to finish the other artworks first, at the moment it feels too much". **ON HOLD: nothing built for B, no new artwork work started.** Fallback that needs no new art: option A (cover on the grid once, on 12-11; trials stay trial-only).

## How it is built (all local, no AI)

Project: `videos/htn-ep/` (outside the git repo).
1. `scripts/analyse.py`: per-bar librosa analysis -> `analysis/*.json|png`. Phrases sit on 8-bar lines in both tracks.
2. `scripts/cut_clips.py [--src half-the-night=PATH pinocchio=PATH]`: 6 clips, start snapped to the kick. **On 11-11 re-run with the masters** (check the snap offsets; same arrangement assumed), then `scripts/features.py`, `scripts/build.py`, re-render.
3. `scripts/layers.py`: splits the FINAL 3000 px cover into sky/back/stars/moon/owl/hill/trees/type by colour keys + OpenCV inpaint (hill under the trees). Recomposite error 1.4/255.
4. `scripts/features.py`: per-frame kick/acid/hats envelopes + 303 scope, inlined in each page.
5. `scripts/build.py`: writes `pieces/<id>/index.html` (HyperFrames 0.9.27). Render: `cd pieces/<id> && npx hyperframes@0.9.27 render -q delivery -o ../../renders/<id>.mp4`.
Python deps run via `uv run --no-project --with librosa|opencv-python-headless|scipy|soundfile` (nothing installed into .venv or system).

## Open

- Hook text: none on the reels yet (motion opens). Any hook text = draft, approved by Amir in the main EP chat.
- "PINOCCHIO" credit line under the cover type on s3/s4: needs Amir's OK like any on-screen text.
- Clip labels (acid hook / arp) come from band analysis, not listening.

## Rules for this chat

- Captions and hook text are drafts only. Amir approves them in the main EP chat.
- Never post or schedule anything. No posting reminders.
- No AI on images without his go; show the exact prompt first.
- No paid promotion.

## Ticket updates (for the System chat to merge)

- 🎬 Socials "Half the Night EP content run-up": status 12-08 night = 7 trial reels approved and final, E posted 20:49, posting order + % scorecard in plans/handovers/socials/htn-trials-posting-pack.md, Canvas sent to Uploads. Next: remaining 6 posts (Amir), 24 h reads, winner shared Fri 12-11 afternoon; story frames + pre-order story not built yet; profile pins + bio line (his text).

### 2026-12-08 20:55 · story loops + stories fix
- Story loops rendered, scanned clean (no jumps, seamless seam): `videos/htn-ep/renders/stories/` st-moon (HTN drop), st-owl (Pinocchio drop), st-trees (HTN acid hook), st-trees-red / st-trees-teal (colour at 0.18, about a third of before). Builder: build_t7.py "st-*" entries.
- Plan page section 6 fixed per main chat: listening party cancelled, no pre-save/pre-order (pre frame = plain "Friday", no link), Out now = Hypeddit smart link (live ~00:00 Fri). Loops shown with ticks. Page version 1796759626-cdc2.
- Open: IG chat's answer on world ideas / colour wash / story music (asked via main chat). Berlin footage = Pexels download needs his yes (archive first); hands need his filming.

### 2026-12-08 21:00 · IG chat answer on stories (via main chat)
- Owl/trees/moon = STORIES only this week, no more cover-world reels. Hands in red light = a REEL plus a raw phone story on the day Amir films it. Berlin/Pexels = left out this week.
- Colour: his taste call. IG advice = cover colours on reels, a light 18% wash OK in stories.
- Music: baked-in audio before release; from Fri 11 the IG music sticker. Silent copies made: `videos/htn-ep/renders/stories/no-audio/` (video only, checked). Each story needs typed words (track name at least) = drafts, his OK in the main chat.

### 2026-12-08 23:40 · Amir unsure about cover-only stories → Pexels board
- Amir: the cover loops feel weird as stories, and a viewer can't tell what they are without text. He wanted stories from the footage researched earlier (System 111: Pexels + Prelinger).
- 12 Pexels clips on the plan page (section 6, ids px-1..px-12, ticks), thumbnails = my screen captures of Pexels previews, links to each clip. Nothing downloaded. Next: his picks → his yes to download → grade red/plum + title type + drop, words = drafts for his OK.
- Page version 1796769574-3058.

### 2026-12-08 23:55 · 10 Pexels stories built
- Amir ticked px 1-8, 11, 12 and said yes to download: 10 clips (89 MB) in `videos/htn-ep/footage/pexels/`, from Pexels under its licence (always combined with our grade, type, music).
- Built with `videos/htn-ep/scripts/build_px_stories.py` → `renders/stories/px/px01..px12.mp4`: 8 s, red/plum grade, Marcellus type on a soft plum band (`assets/layers/story-band.png`), Half the Night drop. Safe zone kept (px02 type moved up off the moon). Scanned: no cuts. Line = "EP · Friday"; `--line "Out now"` for Friday. Words = drafts for his OK in the main chat.
- Amir's tick note: no countdown story ("I don't like countdowns") → that frame needs a replacement.
- Page version 1796770552-a34a (section 6, ids sp-px.., ticks).

### 2026-12-09 00:05 · story picks
- Amir ticked 6 built stories: px03 (moon in clouds), px04 (bare trees up), px05 (big moon in smoke), px06 (lamps in foggy park), px07 (figure under lamp), px11 (red bokeh). Not 01, 02, 08, 12.
- "Out now" versions rendered (`renders/stories/px-outnow/`). Phone folder `renders/stories/to-phone/`: "Friday - pxNN" and "Out now - pxNN" for the 6. Words still drafts for his OK in the main chat. Silent versions for the Fri music sticker not made yet for these.

### 2026-12-09 00:10 · stories calendar page (new artifact)
- Amir asked for the stories on a separate page with a calendar: https://claude.ai/artifact/6RsfK8iPnRK2P2cEe5AfaE (slug 2bf6c3b3-b77d-497f-b082-739773ccac67, db ticks + notes per slot). Source `videos/htn-ep/stories-page/`.
- Suggested days: Wed px03+px04 (Friday) · Thu px06+px07 (Friday, replaces countdown) · Fri reel reshare + px05 Out now (Hypeddit link) + px11 Out now · Sat reel reshare · Sun Pinocchio grid reel reshare if any.
- Amir (mid-turn): "we still need to change the real footage ones" = open, asked what to change.

### 2026-12-09 00:20 · stories in the cover's fonts
- Amir: use the fonts of our artwork. The 6 picked stories rebuilt: "HALF THE NIGHT" Barlow Condensed ExtraBold 124 px, "Inch of Shadow" Pirata One 72 px (no 4% letter-spacing: ffmpeg drawtext has none), "EP · FRIDAY" / "OUT NOW" Barlow 44 px, ivory #EFE6D2. Phone folder + calendar page (version 1796771774-c5db) refreshed. Plan page still shows the older Marcellus versions.

### 2026-12-09 00:25 · stories cut to 3 (Amir: too many, same)
- Amir asked if footage fits the artwork concept. My read: trees + moon echo the cover, the rest is generic night; stories remind followers, reels bring new ones; one raw hands/studio story would beat all of them.
- Amir: set it to trees, clouds, moon. Calendar (version 1796771979-9e73): Wed px04 trees · Thu px03 moon in clouds · Fri reel reshare + px05 OUT NOW + Hypeddit link · Sat reel reshare · Sun Pinocchio reshare if on grid. Phone: `renders/stories/to-phone/picked/` (3 files, numbered). Spares px06, px07, px11 stay in to-phone.

### 2026-12-10 · stories = cover artwork only, Friday start (Amir via main chat)
- Pexels stories dropped. Calendar page updated (Fri: reel reshare + st-moon loop + link; Sat/Sun reshares). Posting pack has a Stories section. Nothing rendered. Silent copy of the dropped Pexels Friday story was made earlier on 12-10 in to-phone/picked (unused now).

### 2026-12-10 · Friday story with words + grid preview
- Amir "u write": `videos/htn-ep/scripts/build_cover_story.py` → `renders/stories/st-moon-outnow.mp4` (cover moon/owl loop + HALF THE NIGHT / Inch of Shadow / OUT NOW in the cover fonts, plum band) + no-audio copy. Phone: `renders/stories/to-phone/friday/`. Calendar version 1796941157-7a51. Words = drafts for his OK in the main chat.
- Amir asked how the grid looks after release: `videos/htn-ep/analysis/grid-after-release-2026-12-10.jpg` (grid_preview.py logic, feed copy from 11-05, so posts since then are missing). Release reel only = cover once on top; with a Pinocchio reel too = the same cover twice side by side (his 11-10 rule: not the same cover several times).
- Pinocchio grid cover options (Amir asked how): `videos/htn-ep/analysis/grid-pinocchio-cover-options-2026-12-10.jpg`. Owl on the red moon (last frame of G, t9-pin-drop) reads clearly different next to the cover; hill+trees (frame of D) looks too close to the cover. Third path = noir campaign painting c1 (on hold since 11-10). Nothing set; his pick.
- Amir asked to see the third way: `videos/htn-ep/analysis/grid-pinocchio-c1-2026-12-10.jpg` (c1 next to the cover: same world, different painting, no title on it). Nothing set.
- Amir: "can u flip c1?" → mirrored copy `videos/htn-ep/analysis/c1-flipped.jpg` (original untouched), preview `analysis/grid-pinocchio-c1-flipped-2026-12-10.jpg`. Nothing set.

### 2026-12-11 · Spotify Canvas clean (ask from ⬆ UPLOADS banners chat, Amir "Yes, clean both")
- Both Canvas pieces copied to `pieces/canvas-half-the-night-noowl-clean` and `pieces/canvas-half-the-night-clean`, background back.png → back-clean.png (local clear, no AI). Old pieces + files untouched.
- New: `renders/canvas-half-the-night-noowl-clean_spotify.mp4` (4.6 MB) and `renders/canvas-half-the-night-clean_spotify.mp4` (4.6 MB): 1080x1920, 7.57 s, H.264 High, 30 fps, no audio. Scanned: no jumps, seam 0.2. Before/after: `analysis/canvas-clean-before-after-2026-12-11.jpg`.

- 2026-12-11: main chat relayed Amir's call: release reel 15:00 (was 18:30), OUT NOW cover story right after, sticker https://hypeddit.com/odz3sy. Stories calendar republished (v 1796988733-b9bb) + posting pack updated. Grid: Amir unsure about posting c1 ("idk im not sure i wanna post it"); my advice = keep Pinocchio off the grid.
- 2026-12-11: Amir picked trial C (Pinocchio acid hook, HTN title card) as the 15:00 release reel; calendar + posting pack note it. 15:00 = the one announcement hour (SC public then too).
- 2026-12-11: Amir approved the rendered OUT NOW story (words final) in the main chat; posts after the 15:00 reel.
- 2026-12-11 ~14:15: OUT NOW story options for Amir: owl + trees rendered (build_cover_story.py now takes moon|owl|trees), in renders/stories/to-phone/friday/ with no-audio copies; sheet analysis/outnow-story-options-2026-12-11.jpg. Music: moon = HTN drop, owl = Pinocchio drop, trees = HTN acid hook. Moon file unchanged. Waits on his pick.
- 2026-12-11 ~14:30: option 4 rendered on Amir's yes: full square cover on warm black + OUT NOW (Barlow 88), slow push-in, HTN drop audio (scripts/build_cover_full_story.py). Friday folder: 'Fri 11 - full cover - OUT NOW' + no-audio. 4-up sheet analysis/outnow-story-options-4-2026-12-11.jpg. My advice: owl or full cover, with HTN on the music sticker.
- 2026-12-11: fact fix from main chat: SoundCloud public since 14:05 (both tracks + EP, checked logged out); only the announcement (reel + stories) is at 15:00. Spotify + SC app story shares (cover art, tap-through) are on the IG plan (ig-agent.md, 3a1e4ef); both possible now.
- 2026-12-11 ~14:45: Amir picked option 2, the OWL OUT NOW story, with its own music (Pinocchio drop). Plan: reel C 15:00 -> owl story + Hypeddit link -> OUT NOW highlight; reel reshare optional; Spotify/SC app shares later as extras. Calendar + posting pack updated.
