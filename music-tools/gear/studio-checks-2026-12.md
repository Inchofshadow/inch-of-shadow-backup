# Studio checks: Sherman hum, Sherman + PCM70 MIDI, latency (2026-12-03)

Research only, nothing changed on the gear. Own archive first (GPT chats 2025-09-16 "Latency with RME UFX 2",
2026-01-15 "Low Latency MIDI Setup"), then manuals, reviews and forums (text only).
Forum lines are reports, not specs. ❓ = not verified on Amir's units.

## 1. Sherman hum (Amir: hum/buzz when the Sherman is connected; RME In 11/12 show signal)
Facts found:
- Forum: the Filterbank's audio jacks are **unbalanced**, and the signal input is **Hi-Z**. Our bay and all
  cables are TRS (balanced). Balanced → unbalanced connections are where ground-loop hum gets in; a loop
  cannot be broken by the cable on an unbalanced line. (Gearspace, Scope Users)
- One owner with a balanced interface → Sherman over XLR-to-TS had a high noise floor from that connection.
- The manual says filter 2 makes more **clock noise** than filter 1 at low frequency settings. This is normal,
  but it sounds like a whine or hiss, not mains hum.
Hypothesis: ground loop on the unbalanced Sherman connection. Amir says it never hummed before, so something
in the power or cabling changed ❓.
Tests for tomorrow, one at a time, speakers down:
1. Unplug only the Sherman's input cable: hum stays → ground/output side. Hum goes → it comes in on the input path.
2. Plug the Sherman's power into the same power strip as the RME.
3. Turn the Sherman's input and drive to zero, change the filter frequency: if the hum follows the
   settings, it is the unit's own noise, not the wiring.
4. Swap the Sherman's out cables for plain mono (TS) cables.
Fix options only if the tests point there (each one costs money, Amir's call): a ground-lift DI box / line
isolator on the Sherman out.

## 2. Sherman MIDI (Amir has MIDI in/out/thru on the rack)
From the original Filterbank manual and reviews. A review says the Filterbank 2 MIDI is "as limited" as the original ❓:
- MIDI notes on **channel 16** (power-on default) fire the **ADSR and AR envelopes**. Notes in the C4 range
  also switch the audio trigger on/off, so the envelopes can fire **only from MIDI**.
- The receive channel changes by sending any program change on the current channel.
- MIDI out sends a note on channel 16 every time an envelope fires (audio or MIDI). Ableton can record it
  and send it back later.
- No CC, no clock, no SysEx.
Use: the MPC or Ableton fires filter hits on the grid, so they are no longer tied to the audio level.
⚠️ The Jan chat had the ARP Odyssey on **channel 16**. If the Sherman ever shares a line with the ARP, both react.

## 3. PCM70 MIDI
- **Program change** recalls presets (50 user registers).
- **Dynamic MIDI**: 10 patches per program, so a MIDI source can move a parameter. Sources include velocity,
  aftertouch, note number, mod wheel, and **MIDI clock rate**.
- Forum: **V3 software** added the MIDI clock **autotempo** feature. Which version Amir's unit runs ❓
  (shown at power-on).
- No source confirmed tap tempo on the PCM70.
- The Jan GPT plan ran MPC Out A → Sherman in → Sherman thru → PCM70 in. Today MPC Out A feeds RME In A
  (recording), so adding both units needs a port or a splitter (shopping list later).

## 4. Latency
Two different problems:
- **A. Ableton plays the synth with MIDI notes** (Polysix, ARP, JV via MPC). Ableton's help page says the
  **External Instrument** device compensates the delay by itself, and its **Hardware Latency** slider adds the
  rest. A MIDI track to the synth plus a separate audio track for recording is **not** compensated, and
  Ableton says it "will likely" drift. Hypothesis: this is why the tries never worked ❓
  (how was it routed?).
- **Amir's way (12-03):** never External Instrument, monitor **off** in Ableton, he hears the synths through
  TotalMix. External Instrument monitors through Live, so what he *hears* while playing gets the buffer delay.
  That is his reason and it holds for monitoring. The recording position is a separate problem.
  For his way: measure each synth's offset, then put a **negative Track Delay on that MIDI track** so the notes
  leave earlier and the recordings land on the grid (forum method, not Ableton docs ❓). One value per synth.
- **B. The machines run their own sequences on Ableton's clock** (Digitakt, Analog Four, 707, RE-303,
  MPC). The fix is **MIDI Clock Sync Delay**, set per output port in Live's MIDI preferences. All four machines
  on the Thru box share RME Out A, so they share one value. The MPC on Out B gets its own value.
- Measuring: put a short 1/16 click in each machine, record it, turn warp off, read the offset in ms from the
  grid. One machine at a time, same buffer and sample rate (the value changes if those change).
- **MPC**: owners report clock **jitter** when the MPC follows a clock. Akai notes claimed a drop from ±11 ms to
  ±5 ms, and one owner sat ~6 ms late and fixed the offset with −6 ms sync delay on that port. Jitter (random
  wobble) cannot be compensated, only the fixed offset. Owners say the MPC is tightest as the clock master. The
  Jan chat notes heavy CPU projects made it worse.
- Driver Error Compensation stays at 0 unless the RME reports wrong latency (Ableton help).
- Studio checklist to fill in: [latency-checklist.md](latency-checklist.md) (12-03).

## Sources
- Sherman: [manual (manualslib)](https://www.manualslib.com/manual/990291/Sherman-Filterbank.html),
  [manual PDF](https://medias.audiofanzine.com/files/sherman-filterbank-manual-476505.pdf),
  [SOS review](https://www.soundonsound.com/reviews/sherman-filterbank),
  [SOS Filterbank 2](https://www.soundonsound.com/reviews/sher-delight),
  [Gearspace MIDI trigger](https://gearspace.com/threads/triggering-sherman-filterbank-with-midi.458086/),
  [Gearspace ADA8200 noise](https://gearspace.com/board/music-computers/1393312-high-noise-level-ada8200-sherman-filterbank-connection.html),
  [Scope Users balanced I/O](https://www.scopeusers.com/ScopeRise/issue_26/bal_qa.htm)
- PCM70: [GB Audio data sheet](https://www.gbaudio.co.uk/data/pcm70.htm),
  [SOS 1987](https://www.muzines.co.uk/articles/total-creative-control/2555),
  [SOS Hands On 1992](https://www.muzines.co.uk/articles/hands-on-lexicon-pcm70/9446),
  [Gearspace versions](https://gearspace.com/board/electronic-music-instruments-and-electronic-music-production/630269-lexicon-pcm-70-version-hype-still-continuing-2.html)
- Latency: [Ableton help: Recordings are out of sync](https://help.ableton.com/hc/en-us/articles/19450890686876-Recordings-are-out-of-sync),
  [Live 11 instrument reference](https://www.ableton.com/en/live-manual/11/live-instrument-reference/),
  [Ableton forum: clock sync delay](https://forum.ableton.com/viewtopic.php?f=1&t=214936),
  [MPC forum: Ableton → MPC jitter](https://www.mpc-forums.com/viewtopic.php?t=218765),
  [MPC forum: latency vs other gear](https://www.mpc-forums.com/viewtopic.php?p=1888412)
