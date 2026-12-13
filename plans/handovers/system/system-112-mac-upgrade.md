# ⚙️ System 112: Mac upgrade to Sequoia (2026-12-08)

Side chat under ⚙️ System. Fable wrote the plan, Opus wrote section 3g and the last answers.
Amir's decision 2026-12-08: PARKED (his final word that day, after going back and forth).
He does not want it as a side chat: the plan waits on the board, the ⚙️ System chat holds it.
Nothing was installed, updated or changed on the Mac.

## The plan
`plans/mac-upgrade-plan-2026-12.md` (commits 9213dcf, c3cfc7b, dea29a4, 43e7e20, a8b3900, f77bd21 and the one with this file).
- Target: macOS Sequoia 15.8.3 (picked by Amir). Tahoe breaks Waves V15 and Kontakt 7; macOS 27 is too early for most makers.
- Why now: Apple's last security update for macOS 14 was 14.8.9 on 6 Aug 2026; Sequoia got four since. Plus Edits and its MCP need 15.1 (⚙️ System 110).
- Order: release 11 Dec, then backup on a new 2 TB SSD (Time Machine + restore test), then the free updates on macOS 14, then Sequoia in a clean window (Thu 17 to Mon 21 Dec, or Sat 26 Dec to Mon 4 Jan).
- Updates first (section 5, step 4): Kontakt 7, Softube Tape / Tape Multi Track / Harmonics, Ozone Imager 2, Auto-Tune Artist, KORG, Serum 2, FabFilter Pro-Q 3 3.29 / Pro-C 2 2.22 / Pro-R 1.20 (fabfilter.com/support/downloads, single installers, not the Total bundle), soothe2 1.3.3.
- Biggest risk by use (section 3g): FabFilter Pro-Q 3 (55 project folders), Volcano 3, Pro-C 2, Lair, Serum, soothe2 (still in 38 folders).
- Never the "Recommended" macOS 27.2.1 in Software Update.

## Open for Amir (from the plan's section 9)
2 TB SSD; Universal Audio hardware; rekordbox 6 vs 7; optional rehearsal on an external SSD.

## Not done
- Second-model read: Opus for Fable's parts, Fable for section 3g.
- Makers not checked: Lair, LEVELS, SketchCassette II, Sugar, SOLO, Frohmager, FUSER.

## Ticket updates (for the ⚙️ System chat to write)
- System 112: plan written; upgrade 🅿️ parked by Amir 2026-12-08. Unparking = start at the plan's section 4 (backup).
- System 110 (Edits MCP): stays parked behind 112; re-check the newest Edits build's minimum macOS when 112 is unparked.
- Noticed, not touched: `ig-heartbeat` last exit code 1 (Instagram chat); empty Pulsar and bloom plugin bundles.

## Lessons
- A build date proves nothing; only a maker statement for that version or a real test does.
- Read the maker's own page before giving a status, not a search summary.
- In an OS upgrade plan, check first whether the current macOS still gets security fixes.
- Check which plugins the projects really use first; it points the whole check.
