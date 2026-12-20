# 🎵 Release 29 · Playlist overlap check (playlist research chat, 2026-12-16)

Started from the ⚙️ System chat on Amir's "Yes, start it" (16 Dec). Runs in the playlist research chat (📝 TEXT · playlists to listen to).

## State
- Acts of all 62 playlists read once from Spotify's public embed pages, text only: `plans/strategy/playlist-acts-2026-12.json` (3,342 different acts; first 100 songs of each list only).
- Phone page (private, https://claude.ai/artifact/WDLJyGYBWpprvBeJMufNXw, version 1797425402-09e4; the note field is a growing box since 16 Dec, limit 3,000 characters): each open row gets an "Already heard" line once a V exists; new filter "🎧 Still to hear"; the count shows "skip N". Worked out live from the ticks in the page.
- Seed list for the YouTube finder and the tastemaker list: `plans/strategy/playlist-approved-acts-2026-12.md`. Empty on 16 Dec: no tick is saved yet.
- Script: `plans/strategy/playlist_overlap.py` (`fetch`, `page`, `seed TICKS.json`). The cut-offs sit in the script and in the page script and must match.
- Note with the finding and the cut-offs: section "Overlap check" in `plans/strategy/playlist-listening-list-2026-12.md`.

## Finding
- The 62 lists share few acts. Largest overlap between two lists: 48%. Only 10 of 3,782 pairs reach 30%.
- Cut-offs set from that: 40% = "Can skip" (new acts named), 20 to 39% = "New acts only", under 20% = stays. The first guess of 60 and 30 would cut almost nothing.
- Expect 2 or 3 "Can skip" lists after about 10 approvals, 6 to 11 after about 20 (simulated, not his ticks).

## How to refresh the seed list after Amir ticks
1. Read the page's `ticks` collection (artifact db), write `{"row-id": "V" or "X"}` to a scratch JSON.
2. `python3 plans/strategy/playlist_overlap.py seed that.json` rewrites the seed list and prints the overlap table.
3. Commit the seed list. The page needs no republish for ticks.
- New playlists on the page: `fetch`, then `page`, then republish index.html.

## Checked
- Playwright at 375 px: 62 rows, no overlap line with no ticks, example of 20 V + 2 X gives 10 "Can skip" and 9 "New acts only", same shares as the script, "Still to hear" shows 30 of 40 open rows, no overflow, no script error.
- A test document written to `ticks/` through the artifact db, read back, then deleted. So the store takes a tick.

## Not checked
- A V or X tick by Amir. His first note (row irl-angel, 16 Dec 13:10, no V or X yet) did save from his signed-in app, so the page's save path works. A phone was not tested.
- Songs past the first 100 of a list. Acts are matched by name only.
- Fable gate: written by Fable, waits for an Opus read.

## Ticket updates (for the ⚙️ System chat; this chat does not write tickets.json)
- 🎵 Release 29: started 2026-12-16.
- 🎵 Release 29: built and committed 2026-12-16. Open until Amir has ticked once and the seed list is refreshed, and until the Opus read.
- New ticket asked by Amir on 2026-12-16 ("add it as a ticket for the board"): 🎵 Release, the "Slowed + Reverb" version idea. An alternate slowed + reverb version of a single released as its own track. His example: Sidewalks and Skeletons, "Goth" 346,633,640 streams, "Goth (Slowed + Reverb)" 118,745,010. To check first: how Symphonic handles alternate versions and the cost; where Spotify draws the line on "duplicates" (newsroom, 20 Oct 2026); whether it works for a small act. Sent to the System chat the same day.
- Not a ticket, for the System chat to hold: Amir said on 2026-12-16 that Sidewalks and Skeletons could be a reference "like R. Missing and Crystal Castles, same world", with "I guess". It sits on 11 of the 62 playlists. Not written into `docs/brand/positioning.md`. He followed them on Instagram the same day (handle from his own link: sidewalksandskeletons) and said they "may be a good source". This chat opens no Instagram page.
- 2026-12-16, on Amir's "add sidewalks and skeletons as a reference": a fourth side on the listening list and its phone page (page version 1797425402-09e4, 69 playlists, 70 files). 25 acts read ("Fans also like" of the act), 630 playlists, 7 sound-led lists added, 6 existing lists got the side. Detail: `plans/strategy/playlist-listening-list-2026-12.md`, section "Fourth reference". `playlist-acts-2026-12.json` was read again for all 69 lists (3,661 acts).
- For the System chat: the reference line in `docs/brand/positioning.md` was asked for the same day (message sent); this chat did not edit it.
- For Release 30 (Slowed + Reverb idea), first data: Spotify's "slowed and reverbed" list (1,678,644 saves) is on 9 of the 25 acts' "Discovered on" pages, and the Groover curator oryviel (playlist "angelcore", 9,886 saves, share rate 6%) asks for "slowed + reverb edits" by name. One signal, not a test.
- Waits for an Opus read (written by Fable).
- 2026-12-16, on Amir's "check which of the other spotify lists are personalized": 8 of the 18 Spotify lists on the page are personalized (field `isAlgotorial` in Spotify's public page data; one case proven by his "Made for Amir" on Indie Sleaze), 10 are not. Table in `plans/strategy/playlist-listening-list-2026-12.md`, section "Personalized Spotify lists". On his "Mark them" the 8 got a "Personalized" mark on the phone page, with one explaining line in the header (page version 1797426573-6c5a).
- Not a ticket, a note for the System chat: on 2026-12-16 Amir found the act WEB (65.6K monthly listeners on his screenshot) through the playlist Cyberpunk Vibes and said: "i guess good ref for crytsal caskets, skelton vibe (a bit less R misiing. R msiing is more soft)". He did not ask to add it as a reference. Nothing written into `docs/brand/positioning.md`. Spotify tag for WEB: not known.
- 2026-12-16, on Amir's "Add and check": WEB (Spotify artist id 2P64joyhsQaekrBR6LZRQ3, 65.6K monthly listeners) is a fifth side on the listening list and its phone page (page version 1797430797-655c, 76 playlists, 77 files). 25 acts read, 573 playlists, 7 lists added, 6 existing lists got the side. Two new ways in: the label Untitled Burial (submit form) and the list Goth Warehouse Rave (an address on the page). Detail: `plans/strategy/playlist-listening-list-2026-12.md`, section "Fifth reference". The System chat added WEB to `docs/brand/positioning.md` the same day (checked: lines 43 and 95). Waits for an Opus read.
- 2026-12-16: Amir's 10 page notes were read (no V or X yet). One taste line saved after his read-back ("yes thats right"): `docs/brand/taste.md`, Patterns, the 80s line. His feedback of the same day: an act he names as a reference is for me to know, no page build unless he asks (memory: reference-mentions-note-only).
- Ticket update, Release 29, 2026-12-16: first ticks are on the page. On Amir's "set the clear ones" I set V on four lists from his own notes (Darkwave, All New Indie, Cyberpunk Vibes, songs that feel like genesis); his notes were kept. Fresh Finds GSA (his note reads as a no) was left open, because I had advised not to cross it; his tap decides. The seed list `plans/strategy/playlist-approved-acts-2026-12.md` is refreshed from these four. Still open on the ticket: an Opus read.
- 2026-12-17: Amir's note on "cold tunes for cold days" was written to the page db for him (his words, no verdict).
- 2026-12-17, correction from Amir: "@casketcassette ( - we tried to dm him once. his inbox is closed". Post-Punk / Darkwave (Casket Cassette) is now "no way in" on the list file and the phone page (37 with a way in, 12 contact only, 27 none). For the System chat: `plans/r03-curator-groundwork.md`, `plans/farewell-curator-outreach-tracker.md` and `plans/strategy/htn-ep-deep-review-2026-12-15.md` still name it as a free or checked DM route; not edited here. Memory: casketcassette-inbox-closed.
- 2026-12-17, Amir's idea (his words: "@ Lady.Scythe - l wanna follow her and in genral i think it will start to collect those contact and follow them before submmiting them"): follow a curator on Instagram before sending a song. Not a rule yet ("i think"). The listening page names 9 Instagram contacts in its "way in" column: Lady.Scythe (Goth Wave), thevirtuee (Post Punk Wave), goth.mtv (Post Punk Dream), pilatusmusic (Letzte Deutsche Welle), oppositemarco (New Wave 2026), gvstavo.dante, Annastortiz, kilwar, radiant.label (platform not named on the page). All handles are as written on the Spotify pages or in our files; none was opened on Instagram from this chat. For the System and Socials chats: follows made for this purpose would need the keep mark, or the unfollow sweep removes them when the curator does not follow back. Not done here (this chat does not touch Instagram or the trackers).
- 2026-12-17, from the 🎬 Socials chat (Amir's ask): of the 9 Instagram names, @Annastortiz and @kilwar are different people and @gvstavo.dante is not available; Radiant takes demos by email. List file and phone page corrected (38 way in, 8 contact only, 30 none). The other six are on his Instagram keep list (their commit 568aa25).
- 2026-12-17: the curator name list of 16 Dec (waves collide, last u-bahn home and the rest) was sent in full to the Own playlists chat on its ask; it was never in a file.
