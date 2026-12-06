# 🎸 Studio: Samples Audit (handover)

Chat: "Samples Audit" (local_de737ae8-bb3a-4886-861f-37031376c43d), running since 2026-08-31.
Written 2026-11-05. Source of truth for the library: `music-tools/STATUS.md`.

Side topics have their own handovers, not copied here:
- MPC: `music-tools/handovers/MPC.md`. It holds everything from the "MPC Live 2 to version 3+
  upgrade analysis" chat (checked 11-05: that chat has had no new messages since 10-22).
- Guitar / music theory: `music-tools/handovers/GUITAR.md` (from the "Guitar learning focus" chat).

## Where it stands

| Area | State |
|---|---|
| Drum racks (Live User Library, `User - Drum Racks/`) | 41 racks from Sep (Drum Machines 26, Eitan Kicks 6, Splice 9), verified 09-11 |
| CC Snares (2 racks, 64 pads) | built 10-22, **untested** until Amir loads them. 11 real CC snares + closest matches by fingerprint |
| Snares by Key (12 racks, 256 pads) | built 10-22, **untested**. One rack per body note, clear-note snares only (prominence >= 24 dB) |
| Digitakt set `SAMPLES MAC/Digitakt/` | 810 + CC Snares 64 + Snares by Key 256, all 48k/16 mono -6 dB. **Not transferred** |
| Serum presets | organised 10-20: 287 new in 13 theme folders, vibe-first names (file names only). 207 that need Serum 2.1.5 parked in `SAMPLES MAC/_Presets not in use yet/_Serum 2 presets waiting for update (need 2.1.5)/` with `PUT_BACK.sh` |
| Diva / Neural DSP | presets filed in their plugin folders. Diva favourites live in its presetsdb by folder+name |
| Vocal chops | Stickz Vocal Chop Toolkit key-checked and sorted into `Vocals & Acapellas/Chops by Key/` |
| Duplicates | 9,437 samples scanned, 20 in-pack copies moved to `~/.Trash/SAMPLES MAC duplicates 2026-10-22` (PUT_BACK.sh). Cluster/Studio Real and Eitan/Primal copies kept on purpose (projects use them) |
| ZERO G discs | scanned, pitch-tagged in names (zerog_pitch/, undo script) |
| PROJECTS backup | 10-25 to Intenso `PROJECTS BACKUP/2026-10-25/` (33 projects, 38.6 GB, md5-verified). Intenso is now full |

## Decisions made (Amir)
- Serum 1 presets are renamed by FILE only. Never rewrite an `.fxp` chunk (crashed Serum 1 on 10-20, all restored).
- Old Serum presets keep their old names; only the new ones got vibe names.
- Serum 2 may show S1 presets; that's fine.
- CC snares: 2 racks (64). Snares by Key: clear-note only, no "leaning" or no-note snares.
- The Witch House snare kit (`DRUM - Snare Witch House.adg`) stays: only 5 of 22 pads overlap with the CC racks.
- PROJECTS backup: DONE folder skipped (his call). Picked list in the restore note on the drive.

## Open decisions / next steps
- Amir loads CC Snares 1/2 and one Snares by Key rack in Live: only that proves the racks work.
- 7 ZERO G files carry an old pitch tag that disagrees with their Snares by Key rack (e.g. `Snare [D# -44] 49` sits in D). Re-check or leave?
- Witch House racks: agreed plan in STATUS.md (3 drum racks + 57 melodic Simplers), not started.
- Tags / description for older Serum presets: wanted, needs a one-preset test in Serum 2 first.
- After a Serum 2 update to 2.1.5+: run PUT_BACK.sh for the 207 parked presets.
- Not backed up anywhere current: DONE (~57 GB), Doom changes (13.7 GB), Men Machine Remix (8.6 GB), Double Figure changes, Dark Morning, Harmony Test Em, dubby, Inch G#. Needs a second drive.
- `music-tools/Music Theory Reference/` has never been committed to git.
- MPC `.xpm` programs: planning stalled at "too many programs".

## Key files
- `music-tools/STATUS.md` (state + rules), `music-tools/SERUM_PLAN.md`
- `music-tools/drumrack/drumrack_tool_v2.py` (rack builder), `drumrack/snare_pitch/` (cc_style_match.py, build_cc_racks.py, build_key_racks.py, *_built.csv, undo_*.sh)
- `music-tools/drumrack/serum_sort/` (names, plan, backups, undo scripts), `drumrack/vocal_keys/`, `drumrack/zerog_pitch/`, `music-tools/dupes/`
- `music-tools/backup/projects_backup.py` + logs; restore note on Intenso `PROJECTS BACKUP/2026-10-25/HOW-TO-RESTORE.md`

## Ticket updates (proposed, not in tickets.json yet)

| # | Ticket | Area note |
|---|---|---|
| 🎸 Studio 1 | Load-test CC Snares 1/2 + one Snares by Key rack in Live; fix if pads load empty | samples |
| 🎸 Studio 2 | Transfer the Digitakt folder (now incl. CC Snares + Snares by Key), then trash `_removed from Digitakt 2026-09-11` | samples |
| 🎸 Studio 3 | Witch House racks (3 drum racks + 57 melodic Simplers), per the STATUS.md plan | samples |
| 🎸 Studio 4 | Re-check the 7 ZERO G pitch tags that disagree with Snares by Key | samples |
| 🎸 Studio 5 | Serum: update to 2.1.5+, run PUT_BACK.sh; then a one-preset test of tags/description for old presets | samples |
| 🎸 Studio 6 | Second backup drive for DONE + Doom + Men Machine + the other unbacked projects | samples / backup |
| 🎸 Studio 7 | MPC 3 upgrade decision: answer the two questions in MPC.md (clip programs? long held notes?), then test on a copy | MPC |
| 🎸 Studio 8 | MPC `.xpm` programs from the sorted sample sets (restart the stalled plan with a small scope) | MPC |
| 🎸 Studio 9 | Commit `music-tools/Music Theory Reference/` to git | guitar |

### Priority fields (Studio parent chat, 2026-11-05, per AREAS.md "Priority"; 0 now)

| # | bucket | who | label | next_step | chrome |
|---|---|---|---|---|---|
| 🎸 Studio 1 | next | amir | Live: test new snare racks | Load CC Snares 1/2 + one Snares by Key rack in Live; report any empty pads | false |
| 🎸 Studio 2 | next | amir | Digitakt: transfer set | Transfer `SAMPLES MAC/Digitakt/` to the Digitakt; then OK trashing the `_removed` folder | false |
| 🎸 Studio 3 | parked | claude | Live: Witch House racks | Build per the STATUS.md plan when Amir asks | false |
| 🎸 Studio 4 | parked | amir | Samples: ZERO G pitch tags | Amir decides: re-check the 7 tags or leave them | false |
| 🎸 Studio 5 | parked | amir | Serum: 2.1.5 update | Amir updates Serum 2 to 2.1.5+; then Claude runs PUT_BACK.sh | false |
| 🎸 Studio 6 | next | amir | Backup: second drive | Get a second drive for DONE + Doom + Men Machine + other unbacked projects | false |
| 🎸 Studio 7 | parked | amir | MPC: 3.x upgrade decision | Amir answers: clip programs? long held notes across sequence changes? | false |
| 🎸 Studio 8 | parked | claude | MPC: .xpm programs | Small-scope restart after 🎸 Studio 7 | false |
| 🎸 Studio 9 | DONE 2026-11-05 | claude | Guitar: theory tool in git | Committed in the folder's own repo (b8825ce), see GUITAR.md | false |

## Log
- 2026-11-30: Bedroom Drummer (new plugin) came with 44 Trigger `.tci` files (header has no "2", likely Trigger 1 format; untested in Trigger 2). Moved on Amir's yes from `~/Downloads/TCI Bedroom Drummer Files` to `~/Documents/Slate Digital Trigger 2 VST/Trigger2Library/Bedroom Drummer/`. Undo: `music-tools/trigger/undo_bedroom_drummer_move.sh`. The zip, installers and video stay in Downloads.
- 2026-12-01: Digitakt inspected via Transfer (read-only). Drive 8% free / 72.2 MB. 21 root folders. MY RACKS = old pre-09-11 copy of our Digitakt set (still has Machines/Misc, old "Ride 01 Rides" names). MY SAMPELS holds ~19 "S-" files at 4.8 MB each (~90 MB). Amir: Snares by Key out of the Digitakt set, Eitan kicks = named ones (93 of 160), vocals = some. Nothing changed yet.
- 2026-12-01: Digitakt layout agreed in principle: MINE / MAC (was "SET", renamed by Amir) / PACKS; MY RACKS to go. Step 1 running: MY SAMPELS (+ My Drums) downloading to SAMPLES MAC/Digitakt Backup 2026-12-01. CC kicks: 8 in Witch House Samples/Drums/Kicks, 4 already in the Digitakt set (Lkick, Vkick, KickCC, KickClapCC); missing Kick6, ULTIMATE_CC 2 [A], 11, 15 [B].
- 2026-12-01: all 8 CC kicks were already in Digitakt/Witch House/Kicks (waveform match 1.0). On Amir's yes, 4 copies renamed to add CC: Kick E 6 / A# 2 / 11 / B 15 -> "... CC WH". Undo: music-tools/drumrack/undo_cc_kick_rename_2026-12-01.sh. Originals untouched. Rough pitch check: CC kicks are NOT all C (D# to B).
- 2026-12-01: STEP 1 DONE. Backup in SAMPLES MAC/Digitakt Backup 2026-12-01: MY SAMPELS 31 + Iggy 6 + Lydon 4 + Vocal 15, My Drums 22 = 78 files, 195 MB, counts match the Digitakt, 0 empty files. S- files are exactly 52.00 s mono 48k each. Next (needs yes): step 2 delete MY RACKS on the Digitakt.
- 2026-12-01: STEP 2 DONE (Amir yes). MY RACKS deleted on the Digitakt via Transfer ("Dir has been deleted"). Root now 20 folders. Free went 8% / 72.2 MB -> 24% / 227.4 MB (~155 MB freed). Transfer right-click menu has Save to Computer / Rename / Delete / Create Folder, so the MINE/MAC/PACKS reorg can be done on the device. Next: build MAC set (needs vocal pick), send it.
- 12-01 Step 3a: Amir picked all 4 vocal groups. MAC set BUILT on the Mac (copies only): `~/Desktop/SAMPLES MAC/Digitakt MAC set 2026-12-01/MAC` = 777 WAVs, 153 MB, all mono 48k/16-bit. Folders: Kicks 116 / Snares Claps 102 / Hats Cymbals 84 / Perc 167 / FX 75 / Vocals 94 / Witch House 139. Dropped: Snares by Key, 67 unnamed Eitan kicks, 30 byte-identical duplicates (list in manifest.csv next to MAC). Script: `music-tools/digitakt/build_mac_set.py`. Originals untouched (1130). NOT sent to the Digitakt yet (needs his yes; 227 MB free there). Open: CC on Lkick/Vkick.
- 12-01 STEP 3 DONE (Amir yes): MAC set sent to the Digitakt via Transfer (drag MAC -> Samples root). Digitakt was disconnected by mistake at file 766: 765 done, 12 failed (5 Crash + 7 Machines OpenHats), one 0-byte stub (KSHMR_sok5). Fixed: stub deleted, Machines OpenHats folder + 5 crashes re-sent, all Done. Checked: Crash 21/21 + OpenHats folder present. Digitakt now 21 root folders, 7% free / 67.5 MB. Not done: per-folder count check of the other 6 MAC folders on the device (their transfers all showed Done). Next (optional): step 4 MINE/MAC/PACKS tidy; trash `_removed from Digitakt 2026-09-11` on his yes; CC on Lkick/Vkick still open.
- 12-01 STEP 4 TEST: Transfer CANNOT move folders on the Digitakt. Dragging a folder onto another in the Digitakt pane does nothing; Rename to "MINE/TEST" gives "Rename failed". The empty TEST folder was deleted; an empty MINE folder is left at the root. Amir deleted some Eitan (TRNSNT1) folders himself; free is now 13% / 129.4 MB. The only way to "move" is: re-upload from the Mac into the new folder, then delete the old one. For MINE, the backup in SAMPLES MAC/Digitakt Backup 2026-12-01 (195 MB) is more than the free space, so the old folders would have to be deleted first. Waiting on Amir's pick.
- 12-01: Amir picked to leave the Digitakt top level flat; the empty MINE folder is deleted (root back to 21 folders). New ask: louder samples + trim the start. Read-only scan (music-tools/digitakt/level_scan.py -> level_scan.csv next to MAC): 762/777 files peak at exactly -6.0 dBFS (our drumrack_tool_v2 --convert default), 15 lower (down to -10.1, mostly Tambourines/Shakers). Start silence (<-50 dB) >5 ms: 159 files (Vocals 67, FX 23, Perc 14). Proposal: v2 copy, peak to -1 dBFS, trim start silence and keep 1 ms, then replace MAC on the Digitakt. Waiting on his go.
- 12-01 LOUDER OWN SOUNDS DONE (Amir: only his own old samples, not MAC). Built `SAMPLES MAC/Digitakt MINE v2 2026-12-01/{MY SAMPELS, My Drums}` from the backup with music-tools/digitakt/build_mine_v2.py. Peaks were raised to -1 dBFS (62 of 78 files; files already louder were not touched). The silence at the start (below -50 dB) was cut, keeping 1 ms with a 1 ms fade-in (30 files); breaks and loops (BRK/loop) were not trimmed, so their timing stays. changes.csv is next to it. On the Digitakt: the old MY SAMPELS + My Drums were deleted and v2 was sent. All 78 transfers show Done (#796-873). Free is 14% / 130.0 MB, which matches the size sent. The original backup in "Digitakt Backup 2026-12-01" is untouched. Note: the quietest sounds got big boosts (Cuckoo A4 loop +28.5 dB, Shahar Breathe +23 dB), so the noise in them is louder too. The MAC set was not changed.
- 12-01: On Amir's yes, CC added to Lkick + Vkick -> "Kick D# Lkick CC WH" / "Kick G# Vkick CC WH". Done in 3 places: SAMPLES MAC/Digitakt/Witch House/Kicks, the MAC set copy, and on the Digitakt (Transfer Rename, checked after refresh). All 8 CC kicks now carry CC. Undo is appended to music-tools/drumrack/undo_cc_kick_rename_2026-12-01.sh (Mac only; the Digitakt is renamed back by hand). Digitakt free: 16% / 153.8 MB.
- 12-01 3-FOLDER LAYOUT (Amir's go), IN PROGRESS. Downloaded the 18 packs from the Digitakt to `SAMPLES MAC/Digitakt 3 folders 2026-12-01/PACKS`: 3,030 WAVs, 459 MB, 0 empty, matching the 3,030 download transfers (spot check: Oberheim DMX 20 = 20). Local MINE = a copy of MINE v2 (78 files). On the Digitakt, everything except MAC was deleted (one confirm, 20 folders); free went 153.8 -> 798 MB. Upload of MINE + PACKS (3,108 files) started at ~17:58. Amir stopped my screen control so he can use his Mac; Transfer keeps running alone. NOT YET VERIFIED: upload finished with no failed rows; root = MAC / MINE / PACKS; free about 150 MB. A failed file shows red in the Transfer list -> re-send only that file.
- 12-01 3-FOLDER LAYOUT DONE + VERIFIED (19:55). Transfers 1-3108 finished; "Clear finished" left the list empty, so 0 failed rows (nothing re-sent). Digitakt root = MAC / MINE / PACKS (3 items). PACKS = 18 items. Free 14% / 129.9 MB (expected ~150; the small gap = drive block overhead). Mac copies kept: Digitakt 3 folders 2026-12-01, MINE v2, MAC set, Backup 2026-12-01.
