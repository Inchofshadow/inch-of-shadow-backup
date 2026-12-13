# 🎵 Release 16 + 18: HTN banners, Spotify header + Canvas (side chat)

Written 2026-12-08 ~03:55. Started from the main 🎵 Release EP chat. Release Fri 2026-12-11, UPC 708208624645.

## Where things stand

- Amir 12-08: banners go up **now** (first said release morning, then "no, now").
- Files (all pass the platforms' own specs, checked 12-08):
  - SoundCloud header A: `Releases/Half the Night EP/Artwork & Designs/Platform sizes/Banners/SoundCloud_2480x520_Header_A-title_Half the Night EP.jpg`, 2480x520, 201 KB (SC help: min 2480x520, JPG/PNG, 2 MB)
  - YouTube banner E: `.../YouTube_2560x1440_ChannelBanner_E-minimal_Half the Night EP.jpg`, 2560x1440, 389 KB (min 2048x1152, 6 MB, title inside the 1235x338 all-devices area: checked in Studio's crop view)
  - Spotify header D: `.../Spotify_2660x1140_ArtistHeader_no-text_D-painting_Half the Night EP.jpg`, 2660x1140, 408 KB (Spotify: min 2660x1140, jpeg/gif/png, no text, no release promo)
- Before-state saved (record before changing): `.../Banners/previous-live-2026-12-08/`
  - `SoundCloud_header_before-HTN_original-2214x464.jpg` (the Pietà pattern header)
  - `YouTube_banner_before-HTN.jpg` 2560x1440
  - `Spotify_header_before-HTN.jpg` 2660x1140 (the roses header)
- Loaded in his Chrome (Inch of Shadow profile, deviceId a9ab2708), **not saved**: Save is Amir's click.
  - SoundCloud tab: header A in the "Position and resize" dialog -> Save
  - YouTube Studio tab: banner E in "Customize banner art" -> Done, then Publish (top right)
  - Spotify for Artists tab: header D in the header editor (position with drag/zoom) -> Save
- S4A: the EP shows (Home, pre-release checklist with "Add Canvas"). Pitch was sent 11-17.
- Canvas: NOT up. Amir 12-08 picked "2 and remove the owl" = the Socials Canvas `videos/htn-ep/renders/canvas-half-the-night_spotify.mp4` without the owl. Sent to the videos chat (🎨 DESIGN · HTN videos, local_d83574e2) to make it and show him; he approves again before upload. E-beat-shimmer is no longer the pick.
- Chrome claim released 03:55.

## Update 12-08 ~04:25

- ✅ SoundCloud header A LIVE (verified on the profile; visual id changed LAjRlM -> v3lDtH).
- ⏳ YouTube banner E: Done clicked, the preview shows E, but Publish (top right of Customization) not clicked yet.
- ⏳ Spotify header D: NOT saved (the profile still shows the roses). Needs a new load: Profile -> header pencil -> Update -> D -> Save.
- ⏳ Canvas: Amir approved the no-owl Canvas in the videos chat ("Yes, send it"). File `videos/htn-ep/renders/canvas-half-the-night-noowl_spotify.mp4` (7.57 s, 1080x1920, H.264, no audio, 3.4 MB) is loaded in S4A Upcoming -> Manage Canvas -> track 1 Half the Night -> Add Canvas. Next + confirm = Amir's click. Pinocchio (track 2) has no Canvas; open whether this one goes there too.

## Spotify header fix (12-08, Amir via main EP chat: "quality was poor ... didn't load it in the proper crop way")

- Measured on open.spotify.com in his Chrome (2560 px window, dpr 1): header box 1857x386 css px, background-size cover, position 50% 15%. A 7:3 image shows only rows ~8-56% of its height on desktop. Official Spotify spec: min 2660x1140, jpeg/gif/png, no text/promo; no crop diagram published. Phone app crop NOT measured (mobile web shows only the avatar): hypothesis = centred crop near 1:1..4:3.
- Old D: 2660x1140 downscale of the cover, moon top at the desktop strip edge, moon at 71% x (a phone square cuts it).
- New, from the approved painting only (no AI): `artwork/edits/htn-noir/build/spotify_header_fix.py`
  - D2 `Spotify_3000x1286_ArtistHeader_no-text_D2-desktop-band_...jpg`: same picture, native 3000 px (no resampling), q95 4:4:4, band TOP=185 so the whole moon sits in the desktop strip; stray dash covered with the cover's sky.
  - D3 `..._D3-centred-moon_...jpg`: D2 + moon/owl + star moved toward the centre (moon x 1760) so a square phone crop keeps the whole moon.
  - A few px of branch tip touch the top of the desktop strip in D2/D3 (hiding them pushes the moon top out).
- Pick page: https://claude.ai/artifact/FdE8A5noaMCBiZ6p1EkKd8 (source `plans/htn-spotify-header-pick/`). Waits on Amir's pick; then load it in S4A (before-image already saved), Save = his click.

## D2 loaded (12-08 ~17:10)

- Amir picked D2 ("without text": the name on the pick page was only a preview of Spotify's own overlay; the file has no text). "make sure the image is HIGH quality": uploaded a lossless PNG `Spotify_3000x1286_ArtistHeader_no-text_D2-desktop-band_lossless_Half the Night EP.png` (1.7 MB, native cover resolution; upscaling would only blur).
- S4A editor: canvas 1696x344 css px (4.9:1), zoom slider at 0, image centred, so it shows rows ~26-74% and cuts the moon top. My drags (real and synthetic) did not move it. Amir drags it down with his mouse, then Save.
- Unknown: whether Save stores the editor's crop or the full file (the old roses header came back as 2660x1140). Check the stored size and the live crop after his Save.

## D2 flipped, no owl (Amir 12-08 "flip it without the owl")

- `Spotify_3000x1286_ArtistHeader_no-text_D2-flipped-noowl_lossless_Half the Night EP.png` (1.7 MB): D2 mirrored, owl removed at full cover resolution with the videos chat's method (moon's own texture patches, no AI; script `artwork/edits/htn-noir/build/spotify_header_d2_flip_noowl.py`, gitignored folder). Name now sits on clean black under the moon (in D2 it ran over the ivory tree).
- Fixed: the stray-dash patch used the old band row (TOP 136); now cover row 648 - TOP. D2 files re-rendered.
- Amir asked whether Spotify's rule needs a different image: the rule (support page) is "don't promote an upcoming tour or album release"; a text-free picture with no date/title isn't a promotion (my reading, not a Spotify statement).
- Amir OK'd the preview ("yeah"); loaded in the S4A header editor 12-08 (replaced the unsaved D2); his mouse positions it (editor ignores my drags), Save = his click.
- Amir (12-08, aside): wants to refresh some of his profile pictures in general. Not in this ticket.

## Live check after Amir's first Save (12-08 ~18:20)

- FACT: Spotify stores the WHOLE upload, rescaled to 2659x1140 JPEG (~354 KB): the editor's centred frame is only a preview, not a crop. Web player: box 1857x386, cover, 50% 15% (his 2560 px window).
- Live result of D2-flipped-noowl: moon top cut. My mistake: its moon top sat at 7.85% of the height = exactly the top edge of that view (the earlier mockup looked fine but had ~1 px margin).
- Fix `..._D2-flipped-noowl-moondown_lossless_...png` (script `artwork/edits/htn-noir/build/spotify_header_moon_down.py`): moon disc at 85% (downscale only), centre at 29% of the height, star kept beside it; old spot covered with the cover's night. Whole moon in a 4.8:1 and a 6:1 view (sheet `slots/spotify-moondown-before-after.jpg`).
- Loaded in the S4A editor; Save = Amir. Lesson: check the live crop with real margins (>=5% of the view), not 'inside the band'.

## Left

1. Verify the 3 saves live (SC profile, YouTube channel page, Spotify profile) after Amir clicks.
2. Canvas: once Amir approves the no-owl version, upload per track in S4A (Music -> Half the Night EP -> each track -> Canvas). Spec 3-8 s, 9:16, 720-1080 px tall, MP4.
3. RM: tick `fmt_canvas` only when the Canvas is live; `promo_assets` when banners + header are live (slug `pinocchio-single`, `release_manager.storage.load_release/save_release`, `.venv/bin/python`). Nothing ticked yet: nothing is live yet.

## Ticket updates (for the System chat to merge)

- NEW (Amir 12-08 aside): refresh profile pictures across platforms. Scope, platforms and photos not discussed yet.

- 🎵 Release 16: banners + header loaded in his Chrome 12-08, waiting on his Save clicks; before-images in Banners/previous-live-2026-12-08. Timing changed: up now, not with the pre-save.
- 🎵 Release 18: EP shows in S4A. Header D loaded (his Save). Canvas pick changed 12-08 to the Socials Canvas minus the owl (videos chat builds, Amir approves again), then upload by 10 Dec.

## Lessons

- YouTube Studio JS reads of image URLs are blocked by the extension (query strings); the public channel page `img` src without `=...` works, then `=w2560-no` gives the full banner.
- Spotify header URL: background-image `i.scdn.co/image/ab676186000010...` on the S4A home is the full 2660x1140 header.
- The first Chrome call is refused while another chat holds the queue; a background `until` loop on `chrome_queue.py status` waits cleanly.

## 12-08 owl version + avatar slip
- Amir dropped the AI repaint: header = real moon WITH the owl, flipped, moon down (`spotify_header_moon_down.py --owl`, no AI, no paid call). File: Spotify_3000x1286_ArtistHeader_no-text_D2-flipped-owl-moondown_lossless_Half the Night EP.png. Loaded in the S4A header slot, Save = his click.
- Slip: my first upload went into the AVATAR file input (S4A editor has two hidden file inputs; find's first hit was the avatar one). Not saved; cancelled; live avatar verified unchanged and recorded in previous-live-2026-12-08/Spotify_avatar_live-2026-12-08.jpg.
- Lesson: in S4A edit-image, pick the file input whose section reads "Header image" (find lists it as next to the "Update" in "Header image"), then screenshot both slots before handing over.
- moon_repaint.py (AI edit script) written but never run; unused.
- 12-08 live check after Amir's Save: open.spotify.com (2560 px) shows the owl header, whole moon, no cut; the name crosses the lower part of the moon (by design of the flip). Avatar id 87228cdb... unchanged (red photo). YouTube channel still shows the roses banner = Publish not clicked. RM `promo_assets`: note added, NOT ticked (waits on YouTube). `fmt_canvas` not ticked (Canvas confirm unverified).
- 12-10 live check (Amir asked): YouTube channel still shows the roses banner (same image id 4dyxQ3...) = banner E not published. S4A Upcoming -> Manage Canvas: "Add" on track 1 Half the Night AND track 2 Pinocchio = no Canvas saved (the 12-08 load was never confirmed). RM notes updated, nothing ticked.
- Path note: the videos folder is at Inch of Shadow/videos/ (NOT under Inchofshadowcode/).
- 12-10 cleanup (Amir yes): 36 unused files from Banners/ moved to the Trash via Finder (Put Back works). Kept: SC A-title, YT E-minimal, Spotify D2-flipped-owl-moondown, previous-live-2026-12-08/. Trashed list:
  - SoundCloud_2480x520_Header_B-art-only_Half the Night EP.jpg
  - SoundCloud_2480x520_Header_C-moonrise_Half the Night EP.jpg
  - SoundCloud_2480x520_Header_D-tree_Half the Night EP.jpg
  - SoundCloud_2480x520_Header_E-minimal_Half the Night EP.jpg
  - Spotify_1080x1920_Canvas_8s-loop_Half the Night EP.mp4
  - Spotify_1080x1920_Canvas_B-moonrise_8s-loop_Half the Night EP.mp4
  - Spotify_1080x1920_Canvas_B-moonrise_poster-frame_Half the Night EP.jpg
  - Spotify_1080x1920_Canvas_C-close_8s-loop_Half the Night EP.mp4
  - Spotify_1080x1920_Canvas_C-close_poster-frame_Half the Night EP.jpg
  - Spotify_1080x1920_Canvas_D-beat-pulse_loop_Half the Night EP.mp4
  - Spotify_1080x1920_Canvas_D-beat-pulse_poster-frame_Half the Night EP.jpg
  - Spotify_1080x1920_Canvas_E-beat-shimmer_loop_Half the Night EP.mp4
  - Spotify_1080x1920_Canvas_E-beat-shimmer_poster-frame_Half the Night EP.jpg
  - Spotify_1080x1920_Canvas_F-beat-calm_loop_Half the Night EP.mp4
  - Spotify_1080x1920_Canvas_F-beat-calm_poster-frame_Half the Night EP.jpg
  - Spotify_1080x1920_Canvas_poster-frame_Half the Night EP.jpg
  - Spotify_2660x1140_ArtistHeader_no-text_B-moonrise_Half the Night EP.jpg
  - Spotify_2660x1140_ArtistHeader_no-text_C-open-sky_Half the Night EP.jpg
  - Spotify_2660x1140_ArtistHeader_no-text_D-painting_Half the Night EP.jpg
  - Spotify_2660x1140_ArtistHeader_no-text_E-sc-look_Half the Night EP.jpg
  - Spotify_2660x1140_ArtistHeader_no-text_F-wide-moon_Half the Night EP.jpg
  - Spotify_2660x1140_ArtistHeader_no-text_G-tree-line_Half the Night EP.jpg
  - Spotify_2660x1140_ArtistHeader_no-text_H-grain-field_Half the Night EP.jpg
  - Spotify_2660x1140_ArtistHeader_no-text_Half the Night EP.jpg
  - Spotify_3000x1286_ArtistHeader_no-text_D2-desktop-band_Half the Night EP.jpg
  - Spotify_3000x1286_ArtistHeader_no-text_D2-desktop-band_lossless_Half the Night EP.png
  - Spotify_3000x1286_ArtistHeader_no-text_D2-flipped-noowl-moondown_lossless_Half the Night EP.png
  - Spotify_3000x1286_ArtistHeader_no-text_D2-flipped-noowl_lossless_Half the Night EP.png
  - Spotify_3000x1286_ArtistHeader_no-text_D2-flipped-owl_lossless_Half the Night EP.png
  - Spotify_3000x1286_ArtistHeader_no-text_D3-centred-moon_Half the Night EP.jpg
  - YouTube_2560x1440_ChannelBanner_A-title_Half the Night EP.jpg
  - YouTube_2560x1440_ChannelBanner_B-art-only_Half the Night EP.jpg
  - YouTube_2560x1440_ChannelBanner_C-moonrise_Half the Night EP.jpg
  - YouTube_2560x1440_ChannelBanner_D-framed_Half the Night EP.jpg
  - YouTube_2560x1440_ChannelBanner_F-sc-look_Half the Night EP.jpg
  - YouTube_2560x1440_ChannelBanner_G-painting_Half the Night EP.jpg
- Amir 12-10: YouTube banner E loaded (his Publish); live not re-checked yet.
- 12-10 YouTube banner E verified LIVE on youtube.com/@InchofShadow (new image id UeAwmA3c...). RM promo_assets TICKED 12-10. Open: Canvas (none saved on either track).
- 12-10 Canvas re-loaded (Amir yes): canvas-half-the-night-noowl_spotify.mp4 in S4A Upcoming -> Manage Canvas -> track 1 Half the Night -> Add (team Inch of Shadow). Preview OK, Next enabled. Next + confirm = Amir's click; then verify + tick fmt_canvas.
- 12-10 Canvas SAVED on Half the Night (S4A Manage Canvas: track 1 = Manage, track 2 Pinocchio = Add). RM fmt_canvas TICKED. Visible to listeners from Fri 11 Dec; check in the app on release day.
- 12-10 Amir spotted grey leftovers in the Canvas (dash + haze right of the small tree, both versions). Amir: 'Yes, clean both' -> asked the videos chat (local_d83574e2) to patch + re-render both as -clean; marked image in the shared notes folder. Then: re-upload no-owl-clean to Half the Night, owl-clean to Pinocchio (Amir confirms each).
- 12-11 00:2x: clean files from videos chat (commit d5e22c1): canvas-half-the-night-noowl-clean_spotify.mp4 + canvas-half-the-night-clean_spotify.mp4 (1080x1920, 7.57 s, ~4.6 MB). Owl-clean LOADED on track 2 Pinocchio (Add Canvas preview shows Pinocchio + owl), Next+confirm = Amir. Track 1 swap to noowl-clean pending (after his confirm).
- 12-11: Pinocchio owl-clean SAVED (Manage). Amir: Half the Night ALSO owl -> old no-owl Canvas removed (Remove Canvas, his ask), owl-clean loaded on track 1, Next+confirm = Amir. Both tracks = canvas-half-the-night-clean_spotify.mp4.
- 12-11 VERIFIED: S4A Manage Canvas preview plays the owl-clean Canvas on track 1 Half the Night and track 2 Pinocchio. RM fmt_canvas note updated (stays ticked). Check in the phone app once the release is live.

## FINAL REPORT 12-11 (side chat done)
- 🛠️ What: SC header A, YouTube banner E, Spotify header (owl moon, flipped, moon down), Spotify Canvas (cleaned owl version) on BOTH tracks.
- 🤔 Why: one look across profiles for the Half the Night EP release (Fri 11 Dec).
- 📊 Result: all live/saved and verified; RM promo_assets + fmt_canvas ticked; 36 unused option files in the Trash; no AI used (moon_repaint.py never run, no API cost).
- Mistakes (mine): 1) Spotify mockups had ~1 px margin, live moon top got cut; 2) first S4A upload went into the AVATAR input (not saved, cancelled); 3) said "Canvas file ready" with a wrong path (videos/ is NOT under Inchofshadowcode); 4) loaded the Canvas 12-08 but never verified it was confirmed: 12-10 check found none saved; 5) the stray dash fixed in the header was not checked in the Canvas.
- Lessons: check live crops with >=5% margin; S4A edit-image has two hidden file inputs, pick the "Header image" one and screenshot both slots; verify each platform save live the next time Chrome is free; a fix found in one asset = check every asset built from the same art; local owl removal flattens a painted moon (Amir kept the owl instead).

## Ticket updates (for ⚙️ System)
- 🎵 Release 16 (banners): ✅ done 12-10, all three live and verified.
- 🎵 Release 18 (Spotify Canvas + header): ✅ done 12-11, header live, cleaned owl Canvas saved on Half the Night + Pinocchio.
- NEW (from 12-08): refresh some profile pictures (Amir's idea), parked, no date.
