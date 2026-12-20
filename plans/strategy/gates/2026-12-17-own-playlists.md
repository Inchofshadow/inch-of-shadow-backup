# Gate record: own playlists (proposal + network plan), 2026-12-17

- What was read, in full: `plans/strategy/own-playlist-proposal-2026-12.md` and `plans/strategy/own-playlist-network-plan-2026-12.md`.
- Written by: Fable 5.2 (14 to 16 Dec). Read by: Opus 5.5, in the 🎵 own-playlists side chat.
- How: every Spotify page the drafts cite as OFFICIAL was opened as text on 17 Dec (`fetch_text.py`, nothing saved in the repo; scratch copies go to the Trash) and the drafts' wording was set against it.
- Verdict: **approve with fixes**. The fixes are made in place in both files. One finding changes the goal wording (finding 1); the rest are precision.

## OFFICIAL claims checked against the page

| Claim in the drafts | Page | Result |
|---|---|---|
| Three search inputs: personal history, current popularity, all-time popularity; "the more streams and followers ... the higher" | Spotify search ranking (artists support) | ✅ matches word for word |
| Search is instant, character-level, item vector "independent of its title", "text matching is not enough" | Spotify Research, Neural Instant Search (2021) | ✅ matches |
| Search results are personal: searching, listening, skipping, saving shape them | Safety and Privacy center, understanding recommendations | ✅ matches |
| LLM intent router for open searches, "Italian 80s disco nostalgia", live in selected markets | Spotify Research, Sept 2025 | ✅ matches; the post also says it is in the main app. Wording widened |
| Spotify hunts "SEO manipulation" and "spammy playlist networks" | Newsroom, 20 Oct 2026 | ✅ quote exact. Context added: the line is in a paragraph on spam and slop tracks. "One account with many keyword lists = that pattern" relabelled HYPOTHESIS |
| Free account can make playlists; "Free and Premium" | Create and edit playlists; Customize your playlist cover | ⚠️ fixed. "Free and Premium" is said only for the in-app cover maker on phone/tablet. The create page names no plan, except: moving songs in the phone app is "Premium only". Desktop drag and drop has no such note |
| Username must not impersonate or mislead | User Guidelines | ✅ matches. That invented curator names are "normal" is own observation, now tagged so |
| Never money or favour for a place, never sell, never bots | User Guidelines | ✅ and wider than written: "accepting or OFFERING to accept any compensation, financial or otherwise". See finding 1 |
| Cover images: copyright, trademark, personal image rights | Image guidelines; cover page | ✅ matches ("can't upload"); "Spotify removes" was softened to what the page says |
| Artist Playlists: personal account, display name to match | Posting artist playlists to your profile | ⚠️ fixed. The page opens with "You can feature any playlist on your artist profile"; personal account + matching display name are the steps it suggests, not a condition. So curator-account lists can be shown. "Shows the owner name" is not on the page: tagged as seen, not checked |
| Artist Pick stays 180 days, playlists allowed | Managing your Artist Pick | ✅ matches |
| No bots, no paid placement services | Artificial streaming page (artists.spotify.com) | ✅ matches |

## Findings and what was done

| # | Finding | Done |
|---|---|---|
| 1 | Both drafts give the lists the job "something to trade" with other curators and acts. The User Guidelines forbid "accepting or offering to accept any compensation, financial or otherwise, to influence ... the content included on ... a playlist". A place-for-place swap is a favour for a place | Wording changed in both files: no swaps; acts are added on merit; telling an act it is on a list carries no ask. Whether Spotify acts on small swaps: unknown, marked HYPOTHESIS |
| 2 | Proposal step 5 says "create in his personal account"; the network plan says a new curator account | Step 5 now names the curator account; proposal status line says the network plan is the newer file |
| 3 | Moving a new single to place 1 or 3 in the phone app needs Premium on Spotify's own page | Note added to proposal step 8 and network plan step 8: do it in the desktop app |
| 4 | The User Guidelines also forbid "crawling" or "scraping, whether manually or by automated means". The song-list step must not start new scripted reads of Spotify | Network plan: step 2 drafts from what is on disk (`playlist-acts-2026-12.json`, listening list) |
| 5 | The two drafts disagree on size: proposal "second list only after 8 weeks", network plan "three now" | Not changed: this is Amir's step-1 decision (three or one) |
| 6 | Image rule wording said "Spotify removes"; the page says "you can't upload" | Fixed |

## Vendor claims and hypotheses (left as labelled)
- artist.tools (CLAIMED, vendor): title strongest, first activity needed, private drops a list, popularity weighs on short searches. Pages not reopened; they stay CLAIMED.
- Jesse Cannon method, Passive Promotion numbers, cost-per-follower range: CLAIMED, as labelled.
- Year-title renaming window, "picked by hand" helps, a list with no count shown has 0 saves: HYPOTHESIS, as labelled.
- All "who ranks" tables: one logged-out session, Germany, 14 and 16 Dec. Not repeated here.

## Not checked
- The search tables themselves (places, saves). Not re-run: a re-run would be new reads of Spotify pages.
- Whether the Artist Playlists row shows the owner's name, and how "Discovered on" picks its lists.
- Spotify's developer terms for writing playlists through the Web API (the "later" option in the network plan).
- Whether any curator name idea is already taken on Spotify or Instagram.
- artist.tools pages, Reddit, Spotify Community.

## Open after the gate (Amir's, step 1 of the network plan)
- Three lists or one.
- The curator account name.
- Attach the lists to the artist profile at the switch (first single's release day) or never.
