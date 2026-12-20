# 🎵 Own playlists (side chat, opened 2026-12-17)

Amir's idea: his own Spotify playlists from a new free account with an internet name, so each single has a sure home. Asked for this chat on 17 Dec 2026. Started from the playlist research chat.

## State
- 17 Dec: Opus gate on the two Fable drafts done. Verdict: approve with fixes. Record: `plans/strategy/gates/2026-12-17-own-playlists.md`.
- Fixes made in `plans/strategy/own-playlist-proposal-2026-12.md` and `plans/strategy/own-playlist-network-plan-2026-12.md`. Biggest: no place-for-place swaps (User Guidelines: "any compensation, financial or otherwise"), so "something to trade" is gone from both.
- Waits on Amir: step 1 of the network plan (three lists or one; curator name; attach at the switch or never).

- 17 Dec, step 1 answers (Amir): three lists; attach them to the artist profile on the first single's release day. Curator name: **plastic roses** (Amir, 18 Dec: "Yes, plastic roses"). The 16 Dec name list from the playlist research chat is now in `plans/strategy/own-playlists/curator-names.md` (shortlist: waves collide, last u-bahn home, last metro home, last subway home, plastic roses).
- 17 Dec, step 2 done on Amir's "Yes, use the API": `plans/strategy/own-playlists-song-lists-2026-12.md` (60 + 60 + 58 songs, reserve per list). Phone page (private): https://claude.ai/artifact/8k5PnxXgB6hGrfLGrB5T15 (slug 3eb3a8f5-6f1f-4003-b467-0142b31195cc), db collection `ticks`, doc id `<list>--<spotify track id>`, field `verdict` V or X. Test doc written, read back and deleted.
- How it was built (all in `plans/strategy/own-playlists/`): `pick_acts.py` (scores acts from disk + his ticks, `ticks.json` is a copy of the listening page's V/X), `fetch_songs.py` (Spotify Web API search, one call per act; Dev Mode: no popularity, top-tracks 403), `build_lists.py` (clean-song rules, 1 known name in 4; KNOWN and DROP sets are Claude's judgement), `render.py` + `page_template.html` -> the md file and `index.html`. API calls on 17 Dec: 227 in all.
- 18 Dec, rebuild on Amir's "yes rebuild, use the 7 neighbourhood names" (first version: his bands buried or missing; he knew few songs, no pictures). `pick_close.py`: each list opens with its neighbourhood bands from `docs/brand/positioning.md`, then acts ranked by how often they sit on the heard playlists next to those bands (weighted by his ticks; side filter; MOVE puts Depeche Mode and Molchat Doma in New Darkwave, Claude's call). Neighbourhood bands use their first clean song, not the newest. `fetch_covers.py`: album pictures via `/v1/tracks` (4 calls), shrunk to 112 px JPEG in `covers/` (180 files, 888 KB, kept on purpose for the page). Page rows now show picture, "your band" or "known" badge, and a "why it's here" line. API calls on 18 Dec: 117 search + 1 test + 4 tracks = 122 (349 in all). Page version 1797550090-b564. No ticks yet in the db.
- 18 Dec, Amir asked: can he export his Spotify likes and the lists be built from his real likes? Yes. He requested the Spotify "Account data" export on 18 Dec; Spotify told him the email comes in about 5 days (📅 ~23 Dec). When the ZIP is in the project: read `YourLibrary.json` (liked tracks), sort the likes into the 3 lists with the same neighbourhood logic, fill short lists from the current page, same page and pictures. Fallback if the mail fails: Cmd+A, Cmd+C in Liked Songs on the Mac app, then read the links with pbpaste.

## Next
- Step 3: Amir listens and ticks. Then read `ticks`, cut the X rows, refill from the reserve, rerender.
- Step 5 titles and descriptions: 3 options each with search words; drafts until he approves in this chat.
- Step 4 covers: tell Amir to open a 🎨 DESIGN side chat.

## Ticket updates (for the ⚙️ System chat; this chat does not write tickets.json)
- New ticket: 🎵 Release, "Own playlists" (curator account, up to three lists). Started 2026-12-17 in this side chat. Gate done 17 Dec.
- For the System chat to hold: the User Guidelines line on compensation "financial or otherwise" also touches any curator swap idea elsewhere (outreach, promo). Not checked in other files from here.
- For the System chat: the User Guidelines forbid "crawling" or "scraping, whether manually or by automated means". The playlist research chat read 69 to 76 Spotify playlist pages with a script (`playlist_overlap.py fetch`, 16 Dec). Flag only; not judged here.
