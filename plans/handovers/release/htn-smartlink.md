# 🎵 Release 19: Half the Night EP smart link (side chat handover)

Written 2026-12-08.

## Decision
- 2026-12-08 Amir picked **B**: no pre-save, because 3 days is too short for one to be worth it. We build a plain smart link in the night Thu 12-10 to Fri 12-11 (~00:00, playbook night-before table), and finish the store links at 09:20.
- Tool: Hypeddit through SymphonicMS > Marketing > Client Offerings. It's free, and we used it for The Deceiver (`hypeddit.com/9ag22d`) and Farewell (`hypeddit.com/4297o2`).
- Symphonic login: https://www.symphonicms.com/auth/login. Amir signs in himself, with Google, a passkey or an email code.

## Night Thu-Fri ~00:00 + Fri 09:20 steps
1. ~00:00: Amir signs in to SymphonicMS. Claude goes to Marketing > Client Offerings > Hypeddit > Access Offering (this opens hypeddit.com/dashboard on the existing account) > New Smart Link > **Create Smart Link** (not Pre-Release).
2. Source = the clean Spotify URL (no `?si=`). At 09:20: audio preview = his own SoundCloud track.
3. Link order:
   1. Spotify
   2. Apple Music
   3. Bandcamp (`https://inchofshadow.bandcamp.com/album/half-the-night?campaign=smartlink`)
   4. Beatport
   5. SoundCloud
   6. YouTube
   Instagram stays above Bandcamp wherever a hub lists socials.
4. Going live is Amir's click. Then check the link logged out.
5. Write the URL into `releases/pinocchio-single.json` and tick `presave_links` via `release_manager.storage` (`.venv/bin/python`).
6. Then use the link in the Linktree, the IG bio (his hands) and the story stickers.

## Done today
- `presave_links` notes and due date (11-30 → 12-11) updated via save_release. The old note was "CTA = FOLLOW on Spotify + pre-save. Hypeddit via SymphonicMS > Marketing, same as The Deceiver."
- Chrome claim released.
- Checked 12-08 in his Chrome: Hypeddit via Symphonic works (The Deceiver + Farewell links there). Nothing created. No Spotify/Apple URL for HTN exists before release, so a plain link can't be built earlier. Symphonic also offers a free Feature.fm integration (not used).
- Playbook `plans/htn-release-day-playbook-2026-12-11.md`: Gate row marked MOVED, ~00:00 row is now the build step.

## Ticket updates (for ⚙️ System)
- 🎵 Release 19: pre-save dropped (Amir 12-08). Smart link built in the night Thu-Fri ~00:00, store links done 09:20 Fri, ⏭️ next. The ticket stays open until the link is live.

## 2026-12-11 ~01:40: link live
- https://hypeddit.com/odz3sy (Amir clicked Create). Checked logged out: title "Half the Night by Inch of Shadow", Play (Spotify) + Buy (Bandcamp, ?campaign=smartlink).
- Lesson: Hypeddit auto-matched wrong links (Apple/iTunes = a film "Sea of Shadows", Deezer + SoundCloud = other people's tracks). Always open step 5 and delete or fix them.
- Lesson: Amir may be signed in to Symphonic in his personal Chrome profile; the login has to happen in the Inch of Shadow profile tab.
- Left for 09:20: Apple Music, Beatport, SoundCloud, YouTube links + audio preview (own SC track). Then the "Listen:" line in both YouTube descriptions (youtube/metadata/12+13, yt_apply.py --apply 12 13).
- `presave_links` ticked via save_release; URL in platform_links.smart_link.
