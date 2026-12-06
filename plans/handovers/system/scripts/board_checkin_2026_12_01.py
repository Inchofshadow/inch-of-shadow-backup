"""⚙️ System: merge the 2026-12-01 area check-in into the board (one-off, kept for the record)."""
import json
from pathlib import Path

P = Path(__file__).resolve().parents[3]
TK, AR = P / "tickets.json", P / "tickets-done-archive.json"
D = "2026-12-01"
board = json.loads(TK.read_text())
arch = json.loads(AR.read_text())
by = {t["id"]: t for t in board["tickets"]}


def note(tid, text):
    by[tid].setdefault("notes", []).append(f"{D} {text}")
    by[tid]["updated"] = D


def base(area, no, tid, label, title, why, helps, status, bucket, who, next_step, done_means, notes, section="General"):
    return {
        "id": tid, "section": section, "lane": "", "area": area, "area_no": no, "label": label, "title": title,
        "why": why, "helps": helps, "status": status, "bucket": bucket, "who": who, "blocked_on": "", "due": "",
        "size": "S", "chrome": False, "metric": "none", "metric_note": "tooling or studio work, no target number",
        "updated": D, "done_means_by": "amir", "next_step": next_step, "done_means": done_means,
        "notes": [f"{D} {n}" for n in notes],
    }


# --- 🎸 Studio 2 done -> archive
st2 = by["ST-02"]
st2.update(status="done", updated=D, next_step="none, done")
st2["notes"].append(f"{D} DONE (🎸 Studio chat check-in): 3,108 uploads, 0 failed; root now MAC / MINE / PACKS; 14% free. "
                    "The old `_removed from Digitakt 2026-09-11` folder was NOT trashed; see plans/handovers/studio/samples-audit.md before any Trash step.")
st2.setdefault("done_means", "Digitakt folder transferred to the Digitakt")

# --- 🎸 Studio 10-15 (proposed in the Studio handovers, numbered here)
studio = [
    base("Studio", 10, "ST-10", "Vocals · famous vocal chains research",
         "Famous vocal chains research: Amir picks one chain to try",
         "His songs need a vocal sound; the research lists the chains of the singers he references.",
         "One chosen chain gives the songs a starting vocal sound instead of guessing.",
         "proposed", "next", "amir",
         "Amir reads music-tools/research/vocal-chains.md and picks one chain to try (or asks for it as a Live rack)",
         "Amir has picked a chain or said none.",
         ["Numbered by ⚙️ System from plans/handovers/studio/vocal-chain-research.md (research done 2026-11-12)."]),
    base("Studio", 11, "ST-11", "Vocals · vocal FX racks in Live",
         "Vocal FX racks in Live (Crystal Castles, Lana Del Rey, Robert Smith, The Weeknd): load test",
         "4 racks were saved by Live on 11-12 but loaded racks have come up empty before.",
         "Proven racks mean a vocal session starts with a working chain.",
         "in-progress", "now", "amir",
         "Amir loads the 4 FX - Vocal racks on fresh tracks and confirms the settings came up",
         "All 4 racks load with their settings, confirmed by Amir.",
         ["Numbered by ⚙️ System from plans/handovers/studio/vocal-racks.md.",
          "12-01 the side chat wrote its final summary + mistakes; its delete failed (app: live work)."]),
    base("Studio", 12, "ST-12", "Gear · Polysix MIDI check",
         "Polysix MIDI check (ModyPoly channel + MPC track)",
         "The Polysix does not answer MIDI from the MPC yet.",
         "The Polysix plays from the MPC like the other gear.",
         "proposed", "now", "amir",
         "Amir runs the 4 checks in music-tools/gear/polysix-midi.md (HOLD blink, OMNI test note, set channel, MPC A/B) and reports back",
         "The Polysix plays notes from the MPC on a known channel.",
         ["Numbered by ⚙️ System from plans/handovers/studio/polysix-midi.md (notes written 2026-11-13)."]),
    base("Studio", 14, "ST-14", "Mixing/mastering rate card + agreement",
         "Mixing/mastering rate card + service agreement",
         "He takes mixing and mastering work and needs clean prices and terms to send.",
         "A ready rate card and agreement make each studio job quick to quote.",
         "in-progress", "next", "amir",
         "Amir answers the agreement numbers + his address; then the Fable gate on the agreement; then the PDF",
         "Rate card and agreement are final PDFs in STUDIO.",
         ["Numbered by ⚙️ System from plans/handovers/studio/mastering-service.md (which proposed 'Studio 11'; that number went to the vocal racks).",
          "Rate card PDF done 11-12, credit condition 11-19; agreement still a draft."]),
    base("Studio", 15, "ST-15", "Plugin colours · Live browser tags",
         "Plugin colours: cleaner Live browser tags from usage evidence",
         "The Live browser tags were out of date after the 10-12 plugin cleanup.",
         "He finds the right plugin by colour while working.",
         "in-progress", "now", "amir",
         "Amir approves the 11-21 colour review, then the ticket closes; the other 24 of the 25 ex-grey plugins stay paused (Amir)",
         "Amir approves the tags.",
         ["Numbered by ⚙️ System from plans/handovers/studio/plugin-colours.md.",
          "All 7 colours reviewed with Amir 11-21. Synths folder: 21 presets; Superior Drummer 3 (11-22) and Mx1K (11-24) added."]),
]
# 🎸 Studio 13: Melodyne first pass, closed by Amir 11-30 as a test -> straight to the archive
st13 = base("Studio", 13, "ST-13", "Vocals · Melodyne first pass",
            "Melodyne first pass (D minor 112 voc rec)",
            "First Melodyne pass on a song vocal.", "Learns the Melodyne steps for the vocal guide.",
            "done", "", "", "none, done", "Closed by Amir 2026-11-30 as a test.",
            ["Numbered by ⚙️ System from plans/handovers/studio/melodyne-prep.md.",
             "11-30 Amir: \"i closed those projects// all of this was a test\". Both Night sets closed unsaved; the Melodyne work in them is void. Lessons in melodyne-prep.md and the vocal guide (music-tools/VOCAL-GUIDE.md)."])

# --- 🎵 Release
note("G-72", "11-30 Amir: \"Not now\" for the smart link / pre-save side chat. Nothing started (🎵 Release chat check-in).")
release26 = base("Release", 26, "G-97", "Symphonic label exceptions",
                 "Half the Night: decide the label exceptions with Symphonic",
                 "A Symphonic takedown takes 1 week to 1 month, covers the whole release and may cost fees.",
                 "Deciding early avoids a forced takedown close to release day.",
                 "proposed", "next", "amir",
                 "Amir decides the label exceptions by 📅 4 Dec (row on the EP tickets page)",
                 "Amir has decided; Symphonic is told if needed.",
                 ["Numbered by ⚙️ System from the 'new ·' row on plans/half-the-night-ep-tickets.html."])

# --- 🎬 Socials
note("G-88", "Sweep 2 DONE 11-28: 20 of 20 unfollowed, ratio 1.11 -> 1.14. Sweep 3 = Amir's 11-30 picks (100 mutuals + 19 DM-only), runs 12-01/03/06/08 (🎬 Socials check-in).")
by["G-88"]["next_step"] = "IG sweep 3 runs on 12-01, 12-03, 12-06 and 12-08 (Amir's 11-30 picks)"
note("G-87", "IG ratio 1.15 on 12-01. Since 11-30 unfollows per session are 16 (Amir \"16\"); follows stay 10. Check stays on 📅 5 Dec at 1.2.")
note("G-12", "11-30 session got 4 of 12 scene likes: 10 targets had not posted in 90 days or were already liked.")
socials = [
    base("Socials", 47, "G-98", "IG follow-pool fixes + alarms",
         "Instagram follow-pool refill fixes A-E + 3 alarms and 2 call savers",
         "The follow pool ran dry; Amir said \"Yes, all five\" (11-28) and \"build the 3 alarms and the 2 call savers\" (11-29).",
         "The IG sessions keep finding people to follow and warn before the pool runs out.",
         "in-progress", "next", "amir",
         "Amir decides the Opus read of the Fable-written commits 380fac2, 71e2836, cc2e310, 506aaa4 (Fable gate)",
         "Fixes live and the second-model read done.",
         ["Built 11-28/29 by the 🎬 Socials chats: 1e73e97, f15bc65, bcf532e, 380fac2, 71e2836, cc2e310, 506aaa4."]),
    base("Socials", 48, "G-99", "HTN per-post stats",
         "Half the Night per-post stats task",
         "The ig/sc-weekly-release-stats tasks were switched off on 11-30 (Amir \"Both off\"), so nothing reads the EP posts.",
         "Each Half the Night post gets its numbers read, so the next release learns from them.",
         "proposed", "next", "amir",
         "Amir says yes to the shape: one per-post read for the Half the Night posts",
         "A per-post stats read runs for the Half the Night posts.",
         ["Proposed by the 🎬 Instagram chat (ig-agent.md 11-30)."]),
]

# --- ⚙️ System: Edits MCP, parked by the macOS minimum
system110 = base("System", 110, "G-100", "Edits MCP",
                 "Edits MCP: connect + test the finishing step on one HTN reel",
                 "Instagram Edits has a local MCP that could finish reels made in HyperFrames.",
                 "Reels could go from our renders into Edits without hand work; publishing stays Amir's click.",
                 "blocked", "parked", "amir",
                 "Blocked: Edits 457.0.0 needs macOS 15.1, his Mac runs 14.8.9; no macOS upgrade before 📅 11 Dec. Re-check the minimum on a newer build first",
                 "Claude Code reads the Edits tool list and one HTN reel is finished through it.",
                 ["Proposed 11-23 in plans/handovers/release/half-the-night-ep.md.",
                  "11-24 Amir deleted the app and installer after it refused to open (Info.plist LSMinimumSystemVersion 15.1)."])
system110["blocked_on"] = "macOS 15.1 (Mac on 14.8.9)"

board["tickets"].remove(st2)
board["tickets"].extend(studio + [release26] + socials + [system110])
arch["tickets"].extend([st2, st13])
board["updated"] = D
TK.write_text(json.dumps(board, indent=2, ensure_ascii=False) + "\n")
AR.write_text(json.dumps(arch, indent=2, ensure_ascii=False) + "\n")
print("ok", len(board["tickets"]), len(arch["tickets"]))
