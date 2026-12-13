# Mac upgrade plan (⚙️ System 112)

Written 2026-12-08 by the ⚙️ System 112 side chat (Fable). Status: PARKED by Amir on 2026-12-08 (final word that day, after going back and forth). Target Sequoia 15.8.3 when unparked, never before the Half the Night release (11 Dec).
Plan only. Nothing was installed, updated, removed or changed on the Mac to write this.
Every page below was read on 2026-12-08.

## 1. Target

**Target: macOS Sequoia 15.8.3.** Picked by Amir on 2026-12-08 ("Sequoia 15.8.3").

| Option | What Apple offers this Mac today | Verdict |
|---|---|---|
| A. Sequoia 15.8.3 | yes | ✅ picked |
| B. Tahoe 26.7.3 | yes | ❌ not now |
| C. macOS 27 Golden Gate 27.2.1 | yes (this is what Software Update pushes) | ❌ not now |

Sources: [Apple, latest versions](https://support.apple.com/en-us/109033), Mac mini (2023) is on Apple's lists for [15](https://support.apple.com/en-us/120282), [26](https://support.apple.com/en-us/122867) and [27](https://support.apple.com/en-us/127255), and `softwareupdate --list-full-installers` on this Mac lists 15.8.3, 26.7.3 and 27.2.1.

Why upgrade at all:
- Security: Apple's last security update for macOS 14 Sonoma was 14.8.9 on 6 Aug 2026. Since then Sequoia got four (15.8 on 14 Sep, 15.8.1, 15.8.2, 15.8.3 on 9 Nov 2026), Sonoma none, and Safari 27 is offered only for Sequoia and Tahoe ([Apple security releases](https://support.apple.com/en-us/100100), read 2026-12-08). This Mac holds logged-in Instagram, SoundCloud and Gmail in Chrome and runs the daily automations.
- Edits and its MCP need macOS 15.1 (⚙️ System 110).
- Hypothesis, from Apple's usual pattern of patching the newest three versions: Sequoia is now the oldest of the three, so it may lose security updates around September 2027.
- Software Update on this Mac offers macOS 27.2.1 as "Recommended". Do not click it; the upgrade uses the command in section 5.

Why Sequoia:
- It is the smallest step that unblocks Edits (needs 15.1, ⚙️ System 110).
- Every maker page I could read supports macOS 15.
- Tahoe 26 breaks two things you have: Waves V15 stops at macOS 15 ([Waves](https://www.waves.com/support/tech-specs/system-requirements)), and Kontakt 7 is not on Native Instruments' list for 26 or 27, only Kontakt 8 ([NI](https://support.native-instruments.com/support/solutions/articles/69000879296-native-instruments-macos-compatibility)).
- macOS 27: Universal Audio "currently being tested", iZotope "not yet officially supported", Native Instruments, Toontrack, Korg, AlphaTheta (rekordbox), Antelope and Spitfire all say wait or testing (links in section 3).
- Second source: the Production Expert tracker counts 114 of 120 audio brands on Sequoia, 81 of 126 on Tahoe, 25 of 129 on macOS 27 (as of 3 Nov 2026) ([tracker](https://www.production-expert.com/macos-audio-compatibility)).

Later steps (26, 27) are a new check of this table, not part of this plan.

## 2. The Mac today

| What | Value |
|---|---|
| Mac | Mac mini 2023 (Mac14,12), Apple M2 Pro, 32 GB |
| macOS | 14.8.9 (23J631) |
| Data volume | 926 GB, 818 GB used, 71 GB free |
| Drives connected | Macintosh HD, Intenso (1 TB, exFAT, USB, 3.1 GB free = full) |
| Time Machine | not set up ("No destinations configured") |
| FileVault | off |
| System Integrity Protection | enabled |
| Audio interface | RME Fireface UFX II (USB), DriverKit driver `de.rme-audio.dkusb` 1.0.56 |
| Kernel extension loaded | `com.uaudio.driver.UAD2System` 11.8.1 (Universal Audio) |
| Rosetta | installed |

## 3. Inventory and status for macOS 15

Legend: ✅ supported · 🟡 needs an update first · ❌ not supported · ❓ not verified. Columns 26 and 27 are there so the next step is easy to judge.

Scan result: 1,492 plugin bundles (530 VST3, 486 VST2, 455 AU, 21 CLAP). 1,479 have an Apple silicon build. Live 12.3 scans VST2 and VST3 only, as in October.

### 3a. The three risk groups first

**Group 1: builds that are not signed by their maker (❓ on any macOS).**
Fact: 246 bundles (124 plugin names) carry no maker signature: 210 are ad-hoc signed, 36 are signed by "TEAM HCiSO". Nine of the 246 (Osirus, OsTIrus, JE8086) are unsigned by their maker's own design and sit in 3b, not here. A maker's compatibility page only speaks for the maker's own build, so none of these can be verified. No maker update or support exists for them. Hypothesis: these are the ones most likely to stop loading after an upgrade.

| Family | Installed | Signature found | 15 |
|---|---|---|---|
| Soundtoys (23 plugins) | 5.5.5 | ad-hoc | ❓ |
| Waves (WaveShell 15.5, 15.10, 15.11) | V15 | ad-hoc | ❓ |
| FabFilter Pro-C 3, Pro-DS, Pro-G, Pro-L 2, Pro-MB, Pro-Q 4, Pro-R 2, Saturn 2, Timeless 3, Twin 3, Volcano 3 | various | TEAM HCiSO | ❓ |
| XLN RC-20 Retro Color 1.5.0 / XO 1.5.4 | | TEAM HCiSO / ad-hoc | ❓ |
| Spectrasonics Omnisphere + FX-Omnisphere | 3.0.0d | ad-hoc | ❓ |
| Toontrack EZdrummer 3 / Superior Drummer 3 | 3.1.1 / 3.4.3 | ad-hoc | ❓ |
| Celemony Melodyne (plugin and app) | 5.4.2 | ad-hoc | ❓ |
| Xfer Serum 2 | 2.0.16 | ad-hoc | ❓ |
| Antares Auto-Tune Artist | 9.2.0 | ad-hoc | ❓ |
| Valhalla Delay, Plate, Room, Shimmer, UberMod, VintageVerb | 2022 to 2023 builds | ad-hoc | ❓ |
| Metric Halo v4 (Character, Dirty Delay, HaloVerb, TransientControl, MixHead, MBSI, Sontec) | 4.0.23 | ad-hoc | ❓ |
| DMG (Dualism, Expurgate, Limitless, Multiplicity, PitchFunk, TrackComp) | | ad-hoc | ❓ |
| D16 (Antresol, Decimort 2, Devastor 2, Fazortan 2, Godfazer, Repeater, Syntorus 2, Tekturon) | | ad-hoc | ❓ |
| KORG M1, MS-20, MS-20FX, MonoPoly, TRITON Extreme | 2.3.x / 1.0.6 | ad-hoc | ❓ |
| Sinevibes (6), Audio Hertz (6), Polyverse (3), Neural DSP Nolly X + Cory Wong X, oeksound spiff 1.4.4, sonible smartLimit, Kush Pusher, FUSER, Unison Sound Doctor, Rumor | | ad-hoc | ❓ |
| Nuro Audio (12 plugins) | 1.5.x | maker signed, but a "Nuro Audio Keygen" app is in Applications | ❓ |

**Group 2: already broken today (not caused by any upgrade).**

| Item | Fact |
|---|---|
| Pulsar Primavera, Pulsar Massive (VST3) | ❌ the bundles are empty: only a signature folder, no plugin inside |
| bloom (VST3 + AU) | ❌ same, empty bundle |
| Intel-only, never loaded by Live 12 native: Serum 1.209 (VST2 + AU), SketchCassette v1, Frohmager VST2, Whamdrive, QuadFrohmage, UAD Antares Auto-Tune Realtime VST2 | unchanged by the upgrade; Apple says Intel apps stop working with macOS 28 ([Apple](https://support.apple.com/en-us/102527)) |

**Group 3: needs an update or a manual step for macOS 15.**

| Item | Installed | 15 | What | Source |
|---|---|---|---|---|
| Softube Tape, Tape Multi Track, Harmonics | 2.5.89 | 🟡 | Sequoia support starts at 2.6.1 / 2.6.2 (via Softube Central) | [Softube](https://www.softube.com/us/release-notes/release-notes-for-version-2-6-1-and-2-6-2-released-on-february-18th-2025) |
| iZotope Ozone Imager 2 | 2.1.0 | 🟡 | iZotope lists 2.2.0 for macOS 15 (via Product Portal) | [iZotope](https://support.izotope.com/hc/en-us/articles/47669667496333-Compatibility-of-iZotope-Products-on-macOS) |
| Auto-Tune Artist | 9.2.0 | 🟡 | Antares: Sequoia with the latest update; chart lists 9.5 for macOS 15. 9.5 moves the licence from Wibu to iLok (via Auto-Tune Central) | [Antares](https://help.antarestech.com/hc/en-us/articles/41117529800596-Compatibility-with-macOS-15-Sequoia) |
| KORG M1, MS-20, MonoPoly, TRITON Extreme | 2.3.0 / 1.0.6 | 🟡 | KORG chart: macOS 15 yes, "Please use the latest versions" (via KORG Software Pass) | [KORG chart](https://www.korg.com/download/global/support/os/pdf/mac_compatibilitychart_KORG_en.pdf) |
| Serum 2 | 2.0.16 | 🟡 | first Mac release; later builds fix preset browser and Live session crashes; no Xfer statement on Sequoia (details in 3f) | [Xfer forum](https://www.xferrecords.com/forums/general/serum-2-freezes-crash) |
| Kontakt 7 | 7.8.1 | 🟡 | NI lists 7.10.7 for macOS 15 (via Native Access) | [NI](https://support.native-instruments.com/support/solutions/articles/69000879296-native-instruments-macos-compatibility) |
| Universal Audio UAD (424 UAD + 71 native plugin names, kernel extension) | 11.8.1 | 🟡 | "The latest UAD software is compatible with ... Sequoia 15, and Tahoe 26". 11.8.1 is fine by version (Sequoia is listed from the 11.6.0 release notes on, see 3f). After the upgrade the UAD driver must be allowed again in Privacy & Security; UA says a reinstall can be needed | [UA overview](https://help.uaudio.com/hc/en-us/articles/210208926-Latest-macOS-Windows-Operating-System-Compatibility-Information), [UA Sequoia](https://help.uaudio.com/hc/en-us/articles/30357449107092-UAD-DSP-Software-Compatibility-with-macOS-Sequoia-15) |
| RME Fireface UFX II driver | DriverKit 1.0.56 | 🟡 | RME's USB DriverKit driver is "for macOS 12.3 and up, macos 13-15, 26 (Apple Silicon)". Compare the installed package with the current download first | [RME downloads](https://rme-audio.de/Downloadbereich.html) |
| Loopback (+ ACE audio driver) | 2.2.12 | 🟡 | "All current versions" support 15, 26 and 27. Update Loopback to the current version first | [Rogue Amoeba](https://rogueamoeba.com/status/) |
| rekordbox 6 | 6.8.4, Intel build (runs in Rosetta) | ❓ | AlphaTheta lists only rekordbox 7.3.0 for macOS 13, 14, 15, 26. Nothing found for version 6 on 15 | [rekordbox](https://rekordbox.com/en/download/) |

### 3b. The rest, by maker

| Item | Installed | 15 | 26 | 27 | Source |
|---|---|---|---|---|---|
| Ableton Live 12 Suite / Live 11 Suite | 12.3 / 11.3.35 | ✅ | ✅ | ✅ | [Ableton](https://help.ableton.com/hc/en-us/articles/115001261150-Mac-Compatibility-Guide-for-Ableton-Live): Big Sur through macOS 27 on Apple silicon |
| iLok License Manager (PACE) | 6.0.2 | ✅ | ✅ | ✅ | [PACE release notes](https://help.ilok.com/ilm_release_notes.html): 6.0.2 "Added support for macOS 27" |
| Native Access | 3.25.2 | ✅ | ✅ | ✅ | NI page above (3.14.0 or later) |
| iZotope RX 11, Neutron 5, Insight 2, Ozone Imager 2, Tonal Balance Control 2, Vocal Doubler | 11.3.0 / 5.0.0 | ✅ | ✅ | ❌ | [iZotope macOS page](https://support.izotope.com/hc/en-us/articles/47669667496333-Compatibility-of-iZotope-Products-on-macOS), [27 statement](https://support.izotope.com/hc/en-us/articles/49050744155021-macOS-27-Golden-Gate-Compatibility-Statement). Tahoe list read through a search summary only |
| iZotope Product Portal | 1.4.9, Intel build | ✅ | ✅ | ❌ | same page: runs through Rosetta |
| Waves V15, the maker's own build | (yours is group 1) | ✅ | ❌ | ❌ | [Waves](https://www.waves.com/support/tech-specs/system-requirements): V15 = macOS 12 to 15, V16 = 13 to 26, V17 = 14 to 27 |
| Waves Central | 15.5.5 | ❓ | ❓ | ❓ | not checked |
| Valhalla FreqEcho, SpaceModulator, Supermassive (maker signed) | 1.2.8 / 3.0.0 | ✅ | ✅ | ❓ | [Valhalla](https://valhalladsp.com/faq/compatibility/) |
| u-he Diva | 1.4.8 | ✅ | ✅ | ✅ | [u-he](https://u-he.com/support/faq/compatibility/): current releases up to macOS 27. Is 1.4.8 current: not checked |
| Sonnox Oxford Inflator, Envolution | 4.00 / 2.00 | ✅ | ✅ | ✅ | [Sonnox](https://support.sonnox.com/hc/en-gb/articles/33952254705810-Operating-System-Format-Compatibility-Guide): current G5 licences, macOS 10.14 to 27 |
| Eventide Quadravox, SplitEQ; Newfangled Elevate, EQuivocate, Punctuate, Saturate | 3.8.4 / 1.0.20 / 1.13.2 | ✅ | ✅ | ✅ | [Eventide forum, maker's post](https://www.eventideaudio.com/forums/topic/latest-os-compatibility-info/). The tracker says Newfangled: wait on 27 |
| The Usual Suspects Osirus, OsTIrus (free, open source) | 1.4.1 (Dec 2024), Apple silicon build, scan "ok" in Live 12.3 | ✅ | ❓ | ❓ | Maker: "Platforms: Windows 7+, macOS 10.13+" and Apple silicon supported ([README](https://github.com/dsp56300/gearmulator), [FAQ](https://theusualsuspects.io/docs/faqs)). Maker: "Our plugins are not signed", so the missing signature is normal here ([Osirus page](https://theusualsuspects.io/downloads/osirus)). No page names Sequoia. The maker's current build is 2.2.31 and its changelog has fixes for macOS 27. No forum report for Sequoia found |
| The Usual Suspects JE8086 | 2.1.4 | ✅ | ❓ | ❓ | same maker pages; the October scan log showed it failing to load in Live already |
| Kazrog KClip Zero | 3.6.0 | ✅ | ✅ | ✅ | [Kazrog](https://kazrog.com/blogs/news/macos-27-compatibility-statement) |
| Slate: Fresh Air, Trigger 2 | 1.1.7 / 2.1.9 | ✅ | ✅ | ✅ | [Slate](https://support.slatedigital.com/hc/en-us/articles/55408100632723-macOS-Golden-Gate-Compatibility): no issues found on 27 |
| Xfer Serum (VST3, maker signed) | 1.368 | ✅ | ❓ | ❓ | [Xfer](https://xferrecords.com/products/serum-2): Big Sur or later on Apple silicon |
| Celemony Melodyne, the maker's own build | (yours is group 1) | ✅ | ✅ | ✅ | [Celemony](https://helpcenter.celemony.com/M5/doc/melodyneStudio5/en/M5tour_VersionHistory?env=standAlone): 5.4.2 has "important adaptations to macOS Sequoia" |
| Spectrasonics Omnisphere 3, the maker's own build | (yours is group 1) | ✅ | ✅ | ✅ | [Spectrasonics](https://www.spectrasonics.net/support/knowledgebase/article/view/114/9) |
| Toontrack, the maker's own build | (yours is group 1) | ✅ | ✅ | ❌ | [Toontrack 26](https://www.toontrack.com/faq/is-toontrack-software-supported-on-macos-26-tahoe/), [27](https://www.toontrack.com/faq/is-toontrack-software-supported-on-macos-27-golden-gate/) |
| Soundtoys 5, the maker's own build | (yours is group 1) | ✅ | ❓ | ❓ | [Soundtoys](https://support.soundtoys.com/article/40-soundtoys-5-compatibility): "OS X 10.15 or higher" |
| KORG Collection, the maker's own build | (yours is group 1) | ❓ | ❓ | ❌ | [KORG](https://www.korg.com/uk/news/2026/0915/): still testing 27 |
| Antelope (driver kext + launcher on disk, no device connected) | | ✅ | ✅ | ❌ | [Antelope](https://support.antelopeaudio.com/support/solutions/articles/42000067002-antelope-audio-os-compatibility-chart) |
| Spitfire BBC Symphony Orchestra + Spitfire app | 1.9.9 / 3.4.17 | ❓ | ❓ | ❌ | [Spitfire](https://support.spitfireaudio.com/en/articles/11815505-macos-27-golden-gate-compatibility-statement); tracker: "testing" on 15 |
| AIR Tape Double Track (inMusic) | 1.0.0.25 | ❓ | ❓ | ❌ | [AIR](https://support.airmusictech.com/support/solutions/articles/69000883545-air-music-tech-macos-27-golden-gate-compatibility) |
| FabFilter Pro-C 2, Pro-Q 3, Pro-R (maker signed) | 2.19 / 3.25 / 1.17 | ❓ | ❓ | ❓ | no macOS statement on [FabFilter](https://www.fabfilter.com/support/faq); tracker: Sequoia supported |
| Plugin Alliance (19 plugins) | | ❓ | ❓ | ❓ | maker page gave a 404; tracker: 15 and 26 supported |
| Softube (8 plugins) + Softube Central | 2.5.89 to 2.6.41 | ❓ | ❓ | ❓ | maker page did not load; tracker: 15 and 26 supported, wait on 27 |
| McDSP MC2000 | 7.3.0 | ❓ | ❓ | ❓ | tracker: 15 supported |
| oeksound soothe2, soothe3 | 1.3.1 / 1.0.6 | ❓ | ❓ | ❓ | tracker: 15 and 26 supported |
| Output Portal, Thermal | 1.2.1 | ❓ | ❓ | ❓ | tracker: 15 supported |
| SSL X-Orcism 2, Synchro Arts VocAlign 6 Pro, TDR Limiter 6 GE, Cableguys ShaperBox 3, Line 6 Helix Stadium Native, Neural DSP Petrucci X, Mastering the Mix LEVELS, ADPTR MetricAB, Fors Junior, SOLO, TSUD, Tundra, Vestral Voices, Vocodine, Sugar, Big Goat, StandardCLIP, MT-PowerDrumKit, Bedroom Drummer, Mx1K, Magic7, TONE3000, Trackspacer, Lair, SketchCassette II, NilsK1v, Clarity M | | ❓ | ❓ | ❓ | not checked one by one |
| Focusrite Control (no device connected) | 3.18.0 | ❓ | ❓ | ❌ | tracker only |
| Max 8 / Max 9, Splice 5.4.15, MacWhisper 7.13, Engine DJ 4.3.0, Docker 4.82.0, TeamViewer 15.50.5 | | ❓ | ❓ | ❓ | not checked |

### 3c. What changed since the October inventory

The October file is at `Inch of Shadow/Documents/ableton-plugins-2026-10-12.md` (not in `~/Documents`).
- New or updated since 13 Oct: Soundtoys 5.5.5 full bundle (23 plugins, 31 Oct), soothe3 1.0.6 (10 Nov), Bedroom Drummer 1.0.9 (15 Nov), Mx1K 1.4.2 (4 Nov), UA Capitol Studios and LA-2A TC (22 and 28 Oct), bloom (13 Nov, empty).
- Still on disk although the October log lists them as removed: Clarity M 2.1.0 (VST3 + AU) and Repro-1 1.1.3 (CLAP only). Not checked further.
- On disk and not in the October list: Nuro Audio (12), TONE3000, Magic7, Trackspacer, FabFilter Pro-C 3, Pro-Q 4, Pro-R 2, Twin 3, Pro-DS.

### 3d. Presets and user data (places and sizes, nothing opened)

| What | Where | Size |
|---|---|---|
| Ableton projects | `~/Desktop/PROJECTS` (54 project folders) | 212 GB |
| Mixes | `~/Desktop/MIXING` | 79 GB |
| Music | `~/Desktop/MUSIC` | 41 GB |
| Samples | `~/Desktop/SAMPLES MAC` | 9.8 GB |
| Ableton User Library | `~/Music/Ableton/User Library` | 2.0 GB |
| Ableton Live Recordings / Factory Packs | `~/Music/Ableton` | 1.6 GB / 0.2 GB |
| Live preferences and plugin scan database | `~/Library/Preferences/Ableton` (9 version folders) | small |
| Serum and Serum 2 presets and tables (incl. User/Witch House, NODE Dark Crystal) | `/Library/Audio/Presets/Xfer Records` | 1.7 GB |
| Serum presets, second place | `~/Music/Xfer/Serum Presets` | 4.6 MB |
| Other system presets (u-he, Neural DSP, McDSP, Valhalla, Softube, Sinevibes ...) | `/Library/Audio/Presets` | 60 MB |
| User presets (Plugin Alliance, Ohm Force, AtrumLab ...) | `~/Library/Audio/Presets` | 3.8 MB |
| Universal Audio presets and plugin data | `/Library/Application Support/Universal Audio` + `~/Library/Application Support/Universal Audio` | 27.7 GB + 6.7 GB |
| Other maker data (iZotope 6.0, Toontrack 1.6 + 0.7, Taqs.im 1.6, Softube 0.9, XLN 0.7, Waves 0.7, NI 0.6, D16 0.3, KORG 0.2 ...) | `/Library/Application Support`, `~/Library/Application Support` | about 15 GB |
| Melodyne data | `~/Music/Celemony` | 2.9 GB |
| Osirus, OsTIrus, JE8086 data (config, patch manager, roms, skins) | `~/Documents/The Usual Suspects` | 16 MB |
| rekordbox library | `~/Library/Pioneer` + `~/Music/PioneerDJ` | 2.1 GB + 1.0 GB |
| Omnisphere STEAM library | `/Users/Shared/STEAM` (a second copy is on the Intenso) | 57 GB |
| Kontakt libraries | `/Users/Shared/India Library`, `West Africa Library` | 4.1 GB |
| Trigger 2, TSUD, Superior Drummer 3.4.3 folder, XO, FabFilter | `~/Documents` | 3.5 + 2.6 + 2.1 GB + small |
| Plugin bundles | `/Library/Audio/Plug-Ins` | 26 GB |
| Licence files (not opened, not printed) | `~/Documents/ActivationCode.spc_key`, `~/Documents/PunchBox Liesnce.d16auth`, five `.nuroactivate` files on the Desktop, PACE/iLok and Waves licence stores in `/Library/Application Support` | small |

A Serum `.fxp` is never opened, rewritten or re-saved by us. The backup copies the folders as they are.

### 3e. Our own setup

| Item | Today | Risk on upgrade |
|---|---|---|
| launchd jobs (6): stats-sync 08:45, ig-dispatcher 09:30, ig-token-refresh 10:30, evening-reports 19:55, ig-heartbeat 22:30, gap-radar Sun 05:00 | all run `~/.local/share/uv/python/cpython-3.11.15-macos-aarch64-none/bin/python3.11` | 🟡 Full Disk Access is tied to that exact file. Hypothesis: the grant survives the upgrade. Check it, do not assume it (memory: exit 2 = check FDA) |
| Release Manager venv | `.venv` on the same uv Python 3.11.15, uv 0.12.3 | ✅ no change expected (hypothesis) |
| System Python | `/usr/bin/python3` 3.9.6 from Command Line Tools 15.3, packages in `~/Library/Python/3.9` (used by `fetch_text.py` and other scripts) | 🟡 hypothesis: a major upgrade can ask to reinstall the Command Line Tools; git comes from the same package |
| Node | nvm: 22.9.0 (default) and 20.19.5 | ✅ lives in the home folder |
| ffmpeg, ffprobe, yt-dlp | `~/.local/bin` (ffmpeg 6.0, arm64). No Homebrew | ✅ lives in the home folder |
| HyperFrames | runs through npx; Playwright Chromium in `~/Library/Caches/ms-playwright` | 🟡 one test render after |
| Chrome | 158; profiles: Amir (Default), Profile 2, Profile 3, Profile 5, Inch of Shadow (Profile 7); plus Chrome for Testing | 🟡 macOS can ask again for Automation / Screen Recording permissions (hypothesis) |
| Claude desktop app | 18.35363.2 (needs macOS 13+), 68 scheduled task folders in `~/.claude/scheduled-tasks` | 🟡 permissions may be asked again (hypothesis) |
| Other people's jobs on this Mac | 3 `com.amir.berlin-*` and 4 `io.gerowallet.*` launchd jobs | not ours; they run through the same upgrade, their chats check them |

Engagement code, config and state were not opened.

### 3f. Your installed versions against macOS 15 (checked 2026-12-08, second pass the same day)

Amir asked: are the versions I have fine for Sequoia? This compares the version on disk with what the maker says about macOS 15.
✅ your version is at or above the maker's Sequoia line · 🟡 update first · ⚪ the maker supports Sequoia but names no minimum version, and your build is older than the current one · ❓ nothing found from the maker.
† = the build on disk is not signed by its maker (group 1). The version number is compared anyway; Amir's call on 2026-12-08 is that these are fine.
"(summary)" = read through a search summary only, not on the page itself. Everything else was read on the maker's page.
soothe2 is out of this check on Amir's word (2026-12-08): replaced by soothe3. One fact to keep: a project saved with soothe2 still loads soothe2 (1.3.1, still on disk), not soothe3. Section 3g shows soothe2 in 38 recent project folders.

**🟡 Update first: the maker says so (all free updates)**

| Plugin | Yours | Maker's Sequoia line | Source |
|---|---|---|---|
| Kontakt 7 | 7.8.1 | 7.10.7 | [NI](https://support.native-instruments.com/support/solutions/articles/69000879296-native-instruments-macos-compatibility) |
| Softube Tape, Tape Multi Track, Harmonics | 2.5.89 (Aug 2024) | 2.6.1 / 2.6.2: "Added support for macOS Sequoia" | [Softube release notes](https://www.softube.com/us/release-notes/release-notes-for-version-2-6-1-and-2-6-2-released-on-february-18th-2025) |
| iZotope Ozone Imager 2 | 2.1.0 | 2.2.0 | [iZotope](https://support.izotope.com/hc/en-us/articles/47669667496333-Compatibility-of-iZotope-Products-on-macOS) |
| Auto-Tune Artist † | 9.2.0 (2023) | Read on Antares' own pages: supported on Sequoia since 11 Dec 2024, "Please open Auto-Tune Central to ensure you've installed the latest update". The legacy chart lists Artist 9.5 for macOS 11 to 15.x. The release notes cover only 9.5.0 and 9.6.0. 9.2.0 is on none of these pages. Note: 9.5.0 moves the licence from Wibu to iLok, done in Auto-Tune Central | [Sequoia page](https://help.antarestech.com/hc/en-us/articles/41117529800596-Compatibility-with-macOS-15-Sequoia) · [chart](https://help.antarestech.com/hc/en-us/articles/41115334630164-Antares-End-Of-Support-Document) · [release notes](https://help.antarestech.com/hc/en-us/articles/47968044541076-Auto-Tune-Artist-Release-Notes) |
| KORG M1, MS-20, MS-20FX, MonoPoly, TRITON Extreme † | 2.3.0 / 1.0.6 (2022) | KORG's chart of 2 Nov 2026 lists KORG Collection on macOS 15 as "Yes" with the note "Please use the latest versions". The chart was read as text and its table layout is lost, so the row match is my reading | [KORG chart](https://www.korg.com/download/global/support/os/pdf/mac_compatibilitychart_KORG_en.pdf) |

**🟡 Update recommended: no maker statement, but the evidence points one way**

| Plugin | Yours | What was found | Source |
|---|---|---|---|
| Serum 2 † | 2.0.16 (Mar 2025) = the very first Mac release | Xfer names no Sequoia version; its requirement is "Big Sur or later for Apple Silicon". On Xfer's own forum, users report Serum 2 freezing or crashing on Sequoia when switching presets (March to May 2025, one in Live 12 on Mac). No Xfer answer in that thread. Later builds fix crashes of that kind: 2.0.20 and 2.0.21 (preset browser), 2.0.23 ("intermittent crash when loading Ableton Live sessions", "intermittent crash in AU version"). Newest is 2.1.4, April 2026 (summary) | [Xfer product page](https://xferrecords.com/products/serum-2) · [Xfer forum thread](https://www.xferrecords.com/forums/general/serum-2-freezes-crash) · [change log, public copy of Xfer's update feed](https://gist.github.com/0xdevalias/a537a59d1389d5aed3bc63b544c70c8d) |

**✅ Version is fine**

| Plugin | Yours | Maker's Sequoia line | Source |
|---|---|---|---|
| Universal Audio UAD (DSP plugins, driver) | 11.8.1 | Sequoia 15 is listed as compatible in the release notes from the 11.6.0 entry (1 Apr 2025) on. The driver still has to be allowed again after the upgrade | [UA release notes](https://help.uaudio.com/hc/en-us/articles/215270403-UAD-Version-History-Release-Notes) |
| UAD native plugins (`uaudio_` names) | all builds on disk are dated January 2025 or later | "November 2024: Support for macOS Sequoia 15"; later entries list Sequoia 15 as compatible | [UA native notes](https://help.uaudio.com/hc/en-us/articles/32181404310420-UAD-Native-Plug-Ins-Release-Notes) |
| iZotope RX 11 | 11.3.0 | 11.2.0 | iZotope page above (list last updated 25 Aug 2026) |
| iZotope Neutron 5 / Insight 2 / Tonal Balance Control 2 / Vocal Doubler / Product Portal | 5.0.0 / 2.6.0 / 2.10.0 / 1.3.0 / 1.4.9 | 5.0.0 / 2.5.0 / 2.9.0 / 1.3.0 / 1.4.8 | same |
| Native Access | 3.25.2 | 3.14.0 | NI page above |
| iLok License Manager | 6.0.2 | 6.0.2 adds macOS 27, so 15 is covered | [PACE](https://help.ilok.com/ilm_release_notes.html) |
| Ableton Live 12 / 11 | 12.3 / 11.3.35 | Live 12 and 11: Big Sur through macOS 27 | [Ableton](https://help.ableton.com/hc/en-us/articles/115001261150-Mac-Compatibility-Guide-for-Ableton-Live) |
| Melodyne † | 5.4.2 | 5.4.2: "important adaptations to macOS Sequoia" | [Celemony](https://helpcenter.celemony.com/M5/doc/melodyneStudio5/en/M5tour_VersionHistory?env=standAlone) |
| u-he Diva | 1.4.8 | 1.4.8: "Supports the latest macOS versions (Sonoma/Sequoia)" | [u-he](https://u-he.com/products/diva/releasenotes.html) |
| Valhalla, all nine (six are †) | builds from 2022 and 2023: VintageVerb 4.0.0, Room 2.0.0, Supermassive 3.0.0, Delay 2.5.1, Plate 1.6.8, Shimmer 1.3.0, UberMod 1.2.8, FreqEcho 1.2.8, SpaceModulator 1.2.8 | 19 Nov 2024: ready for Sequoia, "We didn't have to make any changes to our installers our plugins" | [Valhalla](https://valhalladsp.com/2024/11/19/valhalla-plugins-ready-for-sequoia/) |
| D16 Decimort 2, Devastor 2, Fazortan 2, Syntorus 2, Tekturon, Godfazer † | 2.3.2 / 2.3.2 / 2.2.2 / 2.2.2 / 1.2.2 / 1.2.3 | the same versions are the current ones in D16's chart of 13 Nov 2026, listed for macOS 10.13 to 26 | [D16 chart](https://d16.pl/pub/manuals/D16%20-%20Full%20Compatibility%20Chart.pdf) |
| Softube Saturation Knob / Tube-Tech CL 1B, CL 1B mk II, Classic Channel, Classic Channel mk II | 2.6.30 / 2.6.41 | 2.6.1 or later | Softube release notes above |
| McDSP MC2000 | 7.3.0 | "Mac OS 10.13.x through 26.x" | [McDSP](https://mcdsp.com/support/plug-in-support/) |
| Slate Fresh Air | 1.1.7 (Aug 2026 build) | "macOS Sequoia (15.x) is fully supported with all Slate Digital software", with the latest plugin versions | [Slate](https://support.slatedigital.com/hc/en-us/articles/33301418038291-macOS-Sequoia-Compatibility) |
| Soundtoys † | 5.5.5 | "OS X 10.15 or higher"; 5.5.5 is the newest release in Soundtoys' log (summary) | [Soundtoys](https://support.soundtoys.com/article/40-soundtoys-5-compatibility) |
| Waves V15 † | WaveShell 15.5.79, 15.10.46, 15.11.97 | V15 = macOS 12 to 15. No build number is named | [Waves](https://www.waves.com/support/tech-specs/system-requirements) |
| Omnisphere 3 † | 3.0.0d (Nov 2025) | Omnisphere 3: macOS 13 to 27, "latest versions". Whether 3.0.0d is the latest: not checked | [Spectrasonics](https://www.spectrasonics.net/support/knowledgebase/article/view/114/9) |
| Superior Drummer 3 / EZdrummer 3 † | 3.4.3 / 3.1.1 (Aug 2026) | "macOS Sequoia 15.0 has been compatible with all of our supported plug-ins". No version named | [Toontrack](https://www.toontrack.com/faq/is-toontrack-software-supported-on-macos-15-sequoia/) |
| Cableguys ShaperBox 3 | 3.6.3 | "Mac OS X 10.15 or later"; the current manual is for 3.6.3 (summary) | [Cableguys](https://www.cableguys.com/shaperbox) |
| oeksound soothe3 / spiff † | 1.0.6 / 1.4.4 | current downloads: macOS 10.14 to 27; spiff 1.4.4 is the current version | [oeksound](https://oeksound.com/downloads/) |
| Line 6 Helix Stadium Native | 1.3.3.1 (Aug 2026 build) | Line 6: hardware and software run as expected on Sequoia (summary; the article body did not load as text) | [Line 6](https://kb.line6.com/macos-15-sequoia-compatibility) |
| Osirus / OsTIrus | 1.4.1 | macOS 10.13+ | section 3b |

**⚪ Maker supports Sequoia, names no minimum version, and your build is older than the current one**

For these the maker's page covers Sequoia for its current version. Nothing says the older build fails, nothing says it works. Updating to the current version is the safe path; otherwise the test is opening them after the upgrade (section 6).

| Plugin | Yours | What the maker says | Source |
|---|---|---|---|
| Plugin Alliance | ten bx plugins and three others from Jan 2024 (bx_digital V3 3.10.1 and more); HG-2 1.10.0, HG-2MS 1.3.1, Maag EQ4 1.16.1, two Shadow Hills from Nov 2025 | "Supported Operating Systems macOS 26 down to macOS 13" for the current version (bx_digital V3: Jan 2026) | [Plugin Alliance](https://www.plugin-alliance.com/products/bx_digital-v3) |
| Sonnox Inflator / Envolution | 4.00 / 2.00 (2022 builds) | current G5 licences: macOS 10.14 to 27. Whether your builds count as current: not stated on the page | [Sonnox](https://support.sonnox.com/hc/en-gb/articles/33952254705810-Operating-System-Format-Compatibility-Guide) |
| Eventide SplitEQ, Quadravox; Newfangled (4) | 1.0.20, 3.8.4; 1.13.2 (2024 builds) | "All Eventide and Newfangled Audio plug-ins are compatible"; SplitEQ page: "macOS 10.14+", "A new version is now available" | [Eventide forum](https://www.eventideaudio.com/forums/topic/latest-os-compatibility-info/) · [SplitEQ](https://www.eventideaudio.com/plug-ins/spliteq/) |
| Metric Halo v4 † | 4.0.23.187 (Sep 2024) | "macOS 10.11 through 27.x"; current is 4.1.33.298 | [Metric Halo](https://mhsecure.com/metric_halo/support/downloads.html) |
| D16 Antresol, Repeater † | 1.3.2 / 1.2.2 | chart lists 1.4.0 and 1.2.5 for macOS 10.13 to 26; the range for your older versions was not read | D16 chart above |
| XLN XO, RC-20 † | 1.5.4 (2022) / 1.5.0 (Oct 2025) | XO page: "macOS 10.13 or later" | [XLN](https://www.xlnaudio.com/products/xo) |
| VocAlign 6 Pro | 6 (Apr 2025 build) | "macOS 10.14 or later", Live 10.1.25+ as VST3 | [Synchro Arts](https://synchroarts.zendesk.com/hc/en-us/articles/23943225954711-VocAlign-6-system-requirements) |
| Slate Trigger 2 | 2.1.9 (2023 build) | Slate page above: Sequoia supported, "make sure you're running the latest plugin versions" | Slate page above |
| Sinevibes (six) † | 1.0.5 to 2.0.2 | product pages: "macOS 10.9 or newer (64-bit Apple Silicon and Intel)" | [Sinevibes](https://www.sinevibes.com/albedo/) |
| Polyverse Manipulator, Gatekeeper, I Wish † | 1.4.8 / 1.3.13 / 1.2.11 (2021 builds) | "OSX 10.9+ 64bit" | [Polyverse](https://polyversemusic.com/products/manipulator/) |
| Output Portal, Thermal | 1.2.1 (2023 builds) | "All Output products are officially compatible with macOS 15 Sequoia" (summary; the article link is dead now) | [Output help center](https://support.output.com/) |

**❓ Nothing found from the maker for macOS 15**

| Plugin | Yours | What was found | Source |
|---|---|---|---|
| FabFilter Pro-C 2, Pro-Q 3, Pro-R | 2.19 / 3.25 / 1.17 (Feb 2024) | no macOS line on the download page or in the FAQ. A FabFilter staff forum post from the Sequoia launch period said "not yet supported" and nothing newer was found (summary). Newer builds exist (Pro-Q 3.29) | [FabFilter downloads](https://www.fabfilter.com/download) |
| FabFilter † (Pro-Q 4 4.13, Pro-C 3 3.02, Pro-L 2 2.26 and eight more) | April and June 2026 builds | same: no macOS statement | same |
| Serum | 1.368 (2023) | nothing names Sequoia for Serum 1 | [Xfer](https://xferrecords.com/products/serum-2) |
| DMG Audio (six) † | 2022 builds | news page: Apple silicon and Big Sur notes, nothing on macOS 15 | [DMG news](https://dmgaudio.com/news.php) |
| Spitfire BBC Symphony Orchestra | 1.9.9 (Jul 2025 build) | only Tahoe and macOS 27 statements found, none for Sequoia (summary) | [Spitfire](https://support.spitfireaudio.com/en/articles/11815505-macos-27-golden-gate-compatibility-statement) |
| Neural DSP Archetype Cory Wong X, Nolly X, Petrucci X | 1.0.1 / 1.0.2 / 1.0.0 | no maker statement found; forum posts go both ways (summary) | |
| Nuro Audio (Xvox, Xpitch, Supernova, Blockchain Ultra) | 1.5.x and 1.1.3 (builds Dec 2025 to Feb 2026) | maker pages did not load as text; the builds are over a year newer than Sequoia | |
| Kazrog KClip Zero | 3.6.0 (Jan 2024) | product page has no macOS line | [Kazrog](https://kazrog.com/products/kclip-zero) |
| SSL X-Orcism 2 | 1.0.4 (Oct 2024 build) | SSL support search gave nothing for Sequoia | |
| TDR Limiter 6 GE | 1.2.4 (2021) | maker page did not load | |
| Audio Hertz AMPre, PortaPre, VHS † | 1.0.0 / 1.1.0 / 1.1 | maker site did not load | |

Plain summary: 5 items need an update first because the maker says so, Serum 2 is worth updating, the big families are fine by version, and for the ⚪ and ❓ rows the only real test is opening them after the upgrade (section 6), with the backup as the way back.

### 3g. What your projects actually use (read 2026-12-08)

Read only: the plugin list inside every Live set saved in the last 12 months (183 sets, 67 of them in the last 90 days). Nothing opened in Live; backups, the User Library and `~/Desktop/Gero` left out. Counts = project folders that load the plugin (last year / last 90 days). The full ranking has 256 names; below is what matters for the risk.

**🔴 Most used and no maker statement: FabFilter**

| Plugin | Folders | Status in 3f |
|---|---|---|
| Volcano 3 | 57 / 26 | ❓ |
| Pro-Q 3 (Feb 2024 build) | 55 / 25 | ❓ |
| Pro-C 2 (Feb 2024 build) | 37 / 18 | ❓ |
| Timeless 3 | 33 / 14 | ❓ |
| Saturn 2 | 23 / 13 | ❓ |
| Pro-MB / Pro-G / Pro-Q 4 / Pro-R | 18 / 12 / 5 / 5 | ❓ |

**⚠️ soothe2 is still in the projects**

| Plugin | Folders | Note |
|---|---|---|
| soothe2 1.3.1 | 38 / 21 | taken out of 3f on Amir's word (now on soothe3), but these sets still load soothe2, not soothe3. Current soothe2 is 1.3.3, listed by oeksound for macOS 10.14 to 27 ([oeksound](https://oeksound.com/downloads/)) |

**🟠 On the update-first list (3f) and used**

| Plugin | Folders |
|---|---|
| Auto-Tune Artist | 15 / 13 |
| Serum 2 | 14 / 12 |
| TRITON Extreme / MonoPoly / M1 / MS-20 | 11 / 8 · 11 / 3 · 6 / 4 · 1 / 0 |
| Ozone Imager 2 | 8 / 3 |
| Softube Harmonics / Tape | 7 / 1 · 6 / 0 |
| Kontakt 7 | 1 / 0 |

**🟡 Heavy use, no maker word for the installed version**

| Plugin | Folders | What is known |
|---|---|---|
| Lair (Aberrant DSP, 1.0, May 2024) | 56 / 24 | maker page did not load as text; not checked |
| Big Goat (Audiority, 1.3, Oct 2023) | 33 / 10 | "macOS 11.0 or later" on Apple silicon ([Audiority](https://www.audiority.com/shop/big-goat/)) |
| SplitEQ | 33 / 13 | ⚪ in 3f |
| Thermal / Portal (Output) | 31 / 8 · 15 / 5 | ⚪ in 3f |
| RC-20 | 29 / 17 | ⚪ in 3f |
| HG-2MS / HG-2 / bx_digital V3 / Shadow Hills (Plugin Alliance) | 28 / 13 · 11 / 2 · 28 / 16 · 9 / 3 | ⚪ in 3f |
| Blend v2 (Sinevibes) | 27 / 9 | ⚪ in 3f |
| Serum 1 | 24 / 14 | ❓ in 3f |
| LEVELS (Mastering The Mix, 2.0.4) | 20 / 5 | not checked |
| Oxford Inflator / Envolution | 15 / 4 · 12 / 5 | ⚪ in 3f |
| MBSI, TransientControl (Metric Halo) | 15 / 14 · 10 / 3 | ⚪ in 3f |
| SketchCassette II (Aberrant DSP, 2.2) | 15 / 3 | not checked |
| StandardCLIP (SIR Audio Tools, 1.0.0) | 14 / 7 | "Mac OS 10.13 or newer" ([SIR](https://www.siraudiotools.com/StandardCLIP.php)) |
| Archetype Nolly X / Petrucci X / Cory Wong X | 11 / 11 · 11 / 10 · 3 / 3 | ❓ in 3f |
| VocAlign 6 Pro | 10 / 8 | ⚪ in 3f |
| BBC Symphony Orchestra | 9 / 6 | ❓ in 3f |
| TDR Limiter 6 GE | 9 / 4 | ❓ in 3f |
| SSL X-Orcism 2 | 8 / 4 | ❓ in 3f |
| Limitless (DMG) | 8 / 3 | ❓ in 3f |
| Supernova, Xvox Pro (Nuro) | 6 / 6 · 3 / 3 | ❓ in 3f |
| Sugar, SOLO, Frohmager, FUSER | 11, 10, 7, 11 | not checked |

**✅ Heavy use and fine by the maker:** ShaperBox 3 (55), Tekturon (51), Repeater (42), Diva (29), the Soundtoys plugins (Little MicroShift 22, Little Plate 17 and more), UADx, Osirus / OsTIrus, Melodyne, Neutron 5, Omnisphere, Waves.

Plain summary: the risk sits mainly in FabFilter and soothe2, and both can be updated on macOS 14 before the upgrade. After that, the projects mainly have to prove FabFilter, Lair and Serum.

## 4. Backup before anything

Rule: no upgrade until a full backup exists AND a restore test has passed.

**What is missing, plainly:** the Intenso is full (3.1 GB free) and is exFAT, unencrypted. A full backup of this Mac is about 820 GB. You need **one new external SSD of 2 TB** (1 TB is the bare minimum and leaves no room). Format: APFS, encrypted. Without that drive this plan cannot start.

| # | What | Size | How |
|---|---|---|---|
| 1 | The whole Mac (system, apps, plugins, licences, presets, projects, our repo, `~/.claude`) | about 820 GB | Time Machine to the new SSD, encrypted. This is the way back |
| 2 | Second copy of the work that cannot be re-made: PROJECTS, MIXING, User Library, `/Library/Audio/Presets`, `~/Library/Audio/Presets`, `~/Music/Xfer`, `~/Music/Celemony`, `~/Documents/The Usual Suspects`, rekordbox library | about 300 GB | plain folder copy on the same SSD, outside Time Machine, so one broken backup format cannot take both |
| 3 | Plugin installers and licence files: the installers you still have (Intenso holds `Waves Install` and the Superior Drummer SDX), the licence files from 3d, a screenshot of the iLok License Manager list, the Native Access and UA Connect lists | small | into a folder `installers-and-licences` on the SSD |
| 4 | Our repo with its untracked data: the whole `Inch of Shadow` folder (21 GB, includes `.env`, `.venv`, about 2,150 changed or untracked files) plus a git bundle, and `~/.claude` (5.4 GB) | about 27 GB | same method as the 2026-10-19 backup, to the encrypted SSD |
| 5 | `plans/passwords-2fa/` | 136 KB | it is git-ignored on purpose. It goes only onto the encrypted SSD inside copy 1 and 4, never onto the Intenso or any unencrypted drive |

`~/Desktop/Gero` (34 GB) rides along inside copy 1 only. Nothing in it is touched or listed.

**Proof that the backup restores (before the upgrade):**
1. Time Machine: open the backup, restore one small Live set and one Serum preset folder into a temp folder, compare size and file count with the original.
2. Folder copy: compare file counts and total size of PROJECTS and MIXING, source against copy (the October script did this).
3. Open the restored Live set from the temp folder in Live. It must load with all plugins.
4. Unplug the SSD after the last backup. It stays unplugged during the upgrade.

**Extra safety for the songs:** for every song that matters, freeze the tracks or export stems before the upgrade, first of all on tracks that use a group 1 plugin. Audio on disk survives a dead plugin.

## 5. Order of work

**Before (days before, Mac stays on 14):**
1. Buy the SSD. Run backup 1 to 5 and the restore proof.
2. In Software Update, do not press "Upgrade Now" (that is macOS 27). Check that automatic install of macOS updates is off.
3. Group 1: no action (Amir 2026-12-08). Osirus and OsTIrus: stay on 1.4.1 for the upgrade, no update before it (hypothesis: a jump to 2.2.31 could change how old sets load).
4. Updates on 14, before the upgrade: Kontakt 7 to 7.10.7, Softube Tape, Tape Multi Track and Harmonics to 2.6.1 or later, Ozone Imager 2 to 2.2.0 or later, Auto-Tune Artist to the latest in Auto-Tune Central (the licence moves to iLok there), the KORG plugins to the latest, Serum 2 to the current build, all FabFilter plugins to the current versions, soothe2 to 1.3.3, RME driver if a newer one exists, Loopback to current. Open one project that uses each updated plugin before going on. UAD 11.8.1, Native Access and iLok are already fine. One at a time, open one project after each.
5. Print the songs that matter (freeze or stems).
6. Write down: Live's audio device settings, TotalMix snapshot export, the Login Items list, the Full Disk Access list (screenshots).
7. Final backup, then unplug the SSD.

**The upgrade (one free day, nothing else running):**
1. Quit Live, Chrome, Claude. No session running.
2. Get Sequoia, not 27: `softwareupdate --fetch-full-installer --full-installer-version 15.8.3` ([Apple](https://support.apple.com/en-us/102662)), then open "Install macOS Sequoia" from Applications.
3. Let it finish. No plugin work until the checks start.

**After:**
1. Privacy & Security: allow the Universal Audio software (UA: within 30 minutes of install; if no Allow button shows, reinstall UAD). Allow the RME driver and Loopback's ACE if macOS asks.
2. Login Items: allow UA, PACE/iLok, Waves, RME, Native Access helpers.
3. Open iLok License Manager, Native Access, UA Connect, Waves Central once each; re-authorise only what asks.
4. Open Live 12, let it rescan plugins, then run the checks in section 6.
5. Ours: section 6, second list.

## 6. Checks after

**Yours (about 1 hour):**
- Three projects from different years, each must open with no missing plugin and play:
  - 2023: `Whrn Youre alone Project/Whrn Youre alone.als`
  - 2024: `Smoke Arisen /Smoke Arisen Project/Smoke Arisen2.als`
  - 2026: `I See Am 75 bpm/I See Am 75 bpm Project/I See A Dorian 75 bpm 4.als`
  (You may know better ones; the Half the Night project and one MIXING session should be on the list too.)
- First the most used plugins with no maker statement (section 3g): FabFilter Volcano 3, Pro-Q 3, Pro-C 2, Timeless 3, Saturn 2, Lair, Serum, Serum 2, soothe2. If one is missing, close the project without saving.
- One plugin of each family loads AND shows its presets: UAD, Waves, FabFilter, Soundtoys, Valhalla, iZotope RX and Neutron, Kontakt 7 with a library, Omnisphere with STEAM, Serum and Serum 2 with the Witch House presets, Superior Drummer 3, Melodyne, Auto-Tune, Diva, D16, KORG, Plugin Alliance, Softube.
- Ableton User Library shows in the browser; your vocal racks load.
- Fireface UFX II: sound in and out, TotalMix opens with your snapshot, sample rate switch works.
- rekordbox 6 opens and plays one track from the library.
- Melodyne and RX 11 standalone open. MacWhisper opens.

**Ours (Claude runs these on your go, about 30 minutes):**
- `launchctl list | grep inchofshadow`: all six loaded; kickstart stats-sync and evening-reports, exit code 0, log line written.
- Full Disk Access: the uv `python3.11` file is still on the list; a launchd probe can read `~/Desktop` (same probe as System 69).
- `python3 --version`, `git --version`, `uv --version`, `node --version`, `ffmpeg -version` answer.
- Release Manager starts from `.venv` and `/board` loads.
- HyperFrames: one short test render.
- Chrome: the Inch of Shadow profile opens, still logged in; Claude in Chrome connects.
- Claude desktop app: scheduled tasks list is there; one harmless task runs.
- The owner chats check their own jobs (IG, SoundCloud, Gap Radar, apartment, Gero).

## 7. The way back

If a plugin family is dead and a finished song needs it:
1. Small problem (one plugin): reinstall that plugin from the maker, or use the printed audio. Minutes.
2. Big problem (many plugins, or the interface): go back to macOS 14.
   - Erase the Mac, install macOS Sonoma 14.8.9 (Apple still offers the full installer for this Mac), then Migration Assistant from the Time Machine backup made before the upgrade.
   - Time, estimate: erase and install about 1 hour, restore of about 820 GB about 4 to 8 hours over USB, re-allowing drivers and licences 1 to 2 hours. **Plan one full day.**
   - Work done after the upgrade is not in that backup. Copy new project files to the SSD's folder copy first.
3. A backup made on macOS 15 is not a way back to 14 (hypothesis from Apple's Migration Assistant rules; check before relying on it). That is why the SSD stays unplugged until the checks pass.

## 8. When

Not before Fri 11 Dec (Half the Night). Dated steps in `releases/pinocchio-single.json` and `plans/tickets.json`:

| Date | What | Upgrade? |
|---|---|---|
| Thu 10 Dec | blog premiere goes live | ❌ |
| Fri 11 Dec | release day, listening party 19:00 | ❌ |
| Sat 12 Dec | curator wave starts (🎵 Pinocchio curator wave) | ❌ |
| Mon 14 Dec | DJ promos, Spotify 72 h check, pitch result | ❌ |
| Wed 16 Dec | all platform links collected | ❌ |
| Tue 22 Dec | DJ promo follow-up | ❌ |
| Wed 23 Dec | charts check | ❌ |
| Fri 25 Dec | rotate Spotify Artist Pick | ❌ |
| Tue 5 Jan | stats review | ❌ |

- First clean windows by these two files: **Thu 17 to Mon 21 Dec**, or **Sat 26 Dec to Mon 4 Jan**.
- The daily launchd jobs run 08:45 to 10:30 and 19:55 to 22:30. An upgrade started after 10:30 and finished before 19:55 misses none.
- Instagram and SoundCloud session days are not in these two files. The 🎬 Socials chats name a session-free day before the date is fixed.
- The SSD has to arrive and the backup has to pass first. That decides the real date.

## 9. Open questions for Amir

1. ~~Target~~ answered 2026-12-08: Sequoia 15.8.3.
2. The 2 TB SSD: will you buy one? Nothing starts without it.
3. ~~Group 1~~ answered 2026-12-08: "those plugin should be fine after upgrade". No action on group 1 before the upgrade. They stay ❓ in the table; the backup and the printed audio are the safety net.
4. Do you still use Universal Audio hardware (Apollo or UAD-2)? No UA device is connected today, but the UA kernel driver is loaded. Same question for Antelope and Focusrite (drivers on disk, no device).
5. rekordbox: stay on 6.8.4 (not verified on 15) or move to 7?
6. ~~Scan of the Live sets~~ not needed after answer 3, unless Amir asks for it.
7. Optional rehearsal: install macOS 15 on a second external SSD and boot the Mac from it to test Live and the plugins, with the internal disk untouched. Safer, costs a second drive and about half a day. Yes or no?

## 10. Not verified, said plainly

- Every ❓ above.
- Whether the installed versions of u-he Diva, Sonnox, Loopback, UAD and the RME driver are the makers' current ones.
- Edits: build 457 needed macOS 15.1; a newer build may ask for more. Re-check before the upgrade day.
- How much free space the Sequoia installer needs (71 GB free today; the installer is about 15 GB).
- All time estimates.
