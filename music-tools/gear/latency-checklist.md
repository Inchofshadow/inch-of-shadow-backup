# Latency checklist (studio, one page)

Background and sources: [studio-checks-2026-12.md](studio-checks-2026-12.md) section 4.
Your way stays: monitor **off** in Ableton, you hear the synths through TotalMix. This page only moves the
**recordings** onto the grid. ❓ = a method from forums, test it once before trusting it.

## Before you start (once)
- [ ] Same sample rate and buffer you always work at. Write them here: ______ Hz / ______ samples.
      If either changes later, measure again.
- [ ] One empty Ableton set, tempo 120, warp **off** on every recorded clip.
- [ ] Driver Error Compensation stays at 0.

## A. Notes from Ableton (one synth at a time)
For each synth: Polysix, ARP Odyssey, JV-1010 (via the MPC), any other you play from a MIDI track.
1. [ ] MIDI track to the synth: a clip with 4 short notes, exactly on beats 1, 2, 3, 4.
2. [ ] Audio track on that synth's RME input, record 1 bar.
3. [ ] Zoom in on beat 1. Read how far the start of the sound sits **after** the grid line, in ms.
       Check beats 2-4: if they differ by more than ~1 ms, write it down (that is wobble, not offset).
4. [ ] Set that ms as a **minus** value in the MIDI track's **Track Delay** (mixer section, "Track Delay"
       shown from the mixer view options). ❓
5. [ ] Record again. The hits should now sit on the grid. If not, adjust by the leftover.

## B. Machines on Ableton's clock (their own sequence)
Digitakt, Analog Four, TR-707, RE-303 (all on RME MIDI Out A, through the Thru box) and the MPC (Out B).
1. [ ] Each machine: a pattern with a short hit on every beat, started by Ableton's clock.
2. [ ] Record its audio for 2 bars, read the offset in ms like in A.3.
3. [ ] In Live's MIDI preferences, set **MIDI Clock Sync Delay** on the port:
       - RME **Out A**: one value for all four machines (they share the port). If they differ, use the
         average, or the one you record most.
       - RME **Out B**: the MPC's own value.
4. [ ] MPC: record 4 bars and look at every beat. A wobble that changes from beat to beat is clock
       jitter and no setting removes it. Only the fixed part can be moved.

## The −2 ms on the rear port (Amir chose this, 12-04; Amir sets it, Claude does not touch Ableton)
Names from the Live 12 manual: "Tempo & MIDI Settings", "MIDI Ports" list, "Sync Delay" per device.
1. [ ] Live → Settings → **Tempo & MIDI** tab.
2. [ ] In **MIDI Ports**, find the Output row "USB MIDI Device Port 1" (= RME MIDI 1, rear). Its **Sync** stays on.
3. [ ] Select that row; the **Sync Delay** box shows under the list. Type **−2**, Enter.
4. [ ] Leave Port 2 (front, MPC) as it is.
5. [ ] Check by ear once: 707 + Digitakt against a Live click. Sounds later than before = the sign is the
       other way round, set **+2** ❓ (the manual does not say which way minus moves the clock).

- ✅ 12-04 17:06: set by Claude at Amir's ask. Live 12 shows it as Settings → **Link, Tempo & MIDI** → Output Ports →
  ▶ USB MIDI Device (Port 1) → **MIDI Clock Sync Delay**. Was **0.00 ms**, now **−2.00 ms**. Clock Type Song, Hardware
  Resync "Stop and Start" untouched. Port 2 untouched. Ear check (step 5) still open.

## Write the values here
| Machine | Path | Offset (ms) | Wobble (ms) | Set where | Value |
|---|---|---|---|---|---|
| Polysix | MIDI 1 (Mac "Port 1") → Thru box → A4 Thru, ch 1 | 11.8 (script, 12-04) | 7.3 to 17.2 | Track Delay | start at −12 ❓ check once in Ableton |
| ARP Odyssey | MIDI track, Out A → Thru | | | Track Delay | |
| JV-1010 | MIDI track, Out B → MPC → JV | | | Track Delay | |
| Digitakt | clock: MIDI 1 → Thru box → RME In 5 | ~1.6 on clock (64 bars, 12-04) | blocks 0.5 to 1.9 | Clock Sync Delay MIDI 1 | shared with 707, see below |
| Analog Four | clock, Out A | | | Clock Sync Delay Out A | |
| TR-707 | clock, MIDI 1 → Thru box → RME In 7 | ~2.6 (64 bars, 12-04) | blocks 2.0 to 3.3 | Clock Sync Delay MIDI 1 | −2 for the whole port ❓ (Digitakt 1.6, 707 2.6) |
| RE-303 | clock, Out A → Digitakt Thru | | | Clock Sync Delay Out A | |
| MPC Live II | clock, Out B | | | Clock Sync Delay Out B | |

Send me the table (a photo is fine) and I put the values in the file.

## Script results (12-04, `latency/measure_latency.py`, 44.1 kHz, Ableton closed)
- Scan, one note on each of 16 channels per port: only the **Polysix** answered (Port 1, channel 1, RME In 6).
  Port 2 (MPC / JV-1010): no sound on any channel. ARP Odyssey (In 10), TR-707, RE-303: no sound.
  A silent synth here can be off, on another input, or not set to play notes; it is not proven broken.
- Polysix, 24 notes: median **11.8 ms** late, from 7.3 to 17.2 ms (spread ~10 ms).
  ❓ The number includes the patch's attack and the script's own timing error (not calibrated yet), and it
  is measured outside Ableton.
- Recording only works when the script runs in the app's Terminal panel (macOS gives audio there).
- Second scan (12-04, all synths on, Amir): drum note 36 on Port 1, notes 37 and 60 on Port 2, all 16
  channels. Again only the Polysix answered (10.6 ms on that single note). Idle noise per RME input:
  In 6 −82 dBFS, In 7 −106, In 3/4 −111, the rest −116 to −118 (hypothesis: Polysix, 707 and JV outputs
  are live on their inputs; In 1/2, 8, 10 sit at the bare floor ❓).
- Scan 3 (12-04, RE-303 switched on by Amir): In 8 idle noise rose from -116 to -113 dBFS, so the RE-303's audio reaches RME In 8. Note 48 on all 16 channels of Port 1: still only the Polysix (10.8 ms). The RE-303 does not play from a plain MIDI note (clock test not run).
- Scan 4 (12-04, all synths on, volume up, Amir): idle noise In 1 −108, 2 −109, 3/4 −99, 5 −100, 6 −75, 7 −92,
  8 −102, 9 −78, 10 −118 (nothing), 11/12 −93.
  - Port 1, note 60: **RME In 5** answers on ch 1, 2, 4, 7, 11, 13 (3.6 to 23 ms); note 36: In 5 on ch 1, 2, 4
    (3.1 to 3.7 ms). Point 5 top is "empty" on the map, so which machine feeds In 5 is not known ❓.
  - Port 1 ch 1: Polysix (In 6), 12.5 to 15.2 ms on single notes.
  - Port 2 (MPC / JV), notes 60 + 37, 16 channels: nothing answered.
- Measure 16 notes: Polysix median **11.2 ms**, 8.5 to 15.9 (sd 2.2), matches the 12-04 first run (11.8).
  In 5 ch 4: only 1 of 16 heard. Hypothesis: its sound rings longer than the 0.5 s gap, so the script's
  noise gate misses the next hit ❓ (try a longer gap once we know the machine).
- Amir 12-04: the machine on In 5 is the **Digitakt**. Measured with a 1.2 s gap, 16 notes each:
  ch 1 median **3.4 ms** (3.1 to 3.7), ch 4 median **3.5 ms** (3.1 to 3.8). Spread only ~0.6 ms.
- What that tells us: the script's own timing error is at most ~0.6 ms (the Digitakt run proves it). So
  the Polysix's 7 to 16 ms wobble is real and comes from its own chain (Thru box → Analog Four Thru →
  Polysix MIDI kit), not from the measuring. A fixed Track Delay can only remove its ~11 ms average.
- Scan 5 (12-04, Amir set all Digitakt MIDI channels off): Port 1, note 60, 16 channels, more sensitive
  (−75 dBFS): **only the Polysix** answers (ch 1, In 6). The Digitakt no longer plays notes. No other input
  (1-12) showed any hit, so on the RME only Polysix + Digitakt sounded in the earlier scans.
- Clock test (12-04, `measure_latency.py clock`, Start + 2 bars clock at 120 BPM + Stop):
  - MIDI 1 (rear, Thru box): only **RME In 7 = TR-707** played. First hit 6.0 ms after the first clock.
    The grid numbers are not usable yet: the script counted 71 "hits" in 2 bars (each 707 hit has
    several peaks), so treat 6 ms as a rough first value ❓.
  - Digitakt (In 5), RE-303 (In 8), Analog Four (audio input not on the map ❓): nothing played. Either
    no pattern was loaded / playing, or clock receive is off on them ❓.
  - MIDI 2 (front, MPC): nothing played on any input. Same as the note scans.
- Clock test 2 (12-04, after Amir's 'send'): Digitakt (In 5) still silent. TR-707 (In 7) again: first hit 6.6 ms, median vs grid 4.1 ms, but 43 'hits' in 2 bars (max 32 sixteenths) so the counting is still loose ❓. Rough 707 clock offset: 4 to 7 ms.
- Clock test 3 (12-04, recording saved and read per 1/16, then trashed). Amir: Digitakt and Analog Four
  ran, the MPC did not (the MPC is on the other port, not sent this time).
  Level per RME input during the 2 bars vs before Start:
  In 7 (707) −92 → up to −15 dBFS (plays). In 6 (Polysix) −72 → moves between −83 and −70 (something
  plays it: hypothesis the Analog Four sequencing it over MIDI ❓). In 8 (RE-303) −102 → up to −95 (tiny).
  **In 5 stays flat at −100**: whatever the Digitakt played did not reach RME In 5. Analog Four audio is on
  no RME input 1-12.
- Clock test 4 (12-04, 4 bars, Amir watching TotalMix In 5): In 5 flat again (-100, peak -87); In 7 707 plays (peak -3.5); In 6 moves; In 8 tiny (peak -80). Recording trashed.
- Clock test 5 (12-04, 4 bars, each 707 hit found by its attack, 1 ms frames): 25 hits. 20 sit on the 1/16 grid,
  **median ~2.8 ms late**, range 0.4 to 5.1 ms. 5 hits sit 15 to 56 ms off the grid: hypothesis the 707's
  shuffle / flam or notes off the 1/16 grid in its pattern ❓, not timing error. Digitakt not measurable on
  audio now (Amir switched its channels off, 12-04). Recording trashed.
- MPC clock test (12-04, MIDI 2 / Mac Port 2, 4 bars, after Amir set MPC sync receive): nothing played. In 1/2 peak -95/-94 (floor). Port 2 has never produced a sound (notes or clock). Next: midi_listen.py to see which Mac input the Polysix keys and the MPC arrive on.
- Correction (12-04): clock test 5's own printout shows **In 5 (Digitakt) with 84 hits, first at 2.5 ms**, so the
  Digitakt did play on clock in that run. My note above ("Digitakt not measurable") was wrong; the recording was
  already trashed, so the Digitakt clock offset needs one more run.
- After Amir fixed swapped cables (12-04): Port 2 note scan (16 ch, −75 dBFS) = nothing; Port 2 clock 4 bars =
  nothing on In 1-12 (In 1/2 peak −95, floor −108). Recording trashed.
- 12-04: Amir: the MPC DID play on the Port 2 clock run. So clock path RME front MIDI 2 -> MPC In works. But RME In 1/2 got no audio (peak -95, floor -108 = quietest inputs). MPC audio is not reaching In 1/2 ❓ (MPC main volume, its output cable, or a front patch in bottom 1/2 breaking the normal).
- Long run (12-04, 64 bars = 2 min 8 s at 120 BPM, `analyze_clock.py`, medians per 8 bars):
  - Digitakt (In 5): overall **1.6 ms**, 8-bar blocks 0.5 to 1.9 ms. No drift.
  - TR-707 (In 7): overall **2.6 ms**, blocks 3.3 → 2.0 ms (1.3 ms change over 2 min, inside its wobble).
    Off-grid hits at about ±16 and +29 ms come back every block: part of its pattern (shuffle / flam ❓).
  - Answer to Amir: a longer loop does **not** change the offset in a way that matters. Machines on clock
    follow every tick, so they cannot slowly drift away. One value per port is enough.
  - MPC (MIDI 2): 64 bars, nothing on In 1/2. Then 8 bars reading **all 30 RME inputs**: In 1/2 floor
    −108 / peak −95, nothing; In 13-30 digital zero (nothing connected). Amir hears the MPC fine on the
    speakers when he plays it himself, so its sound reaches the speakers by a path that is not RME In 1-30 ❓.
- 12-04 pad test: 20 s capture while Amir was asked to hit MPC pads: In 1/2 rms -108 / peak -95 (floor). Waiting: did he play and hear it in that window.
- 12-04 pad test 2 (45 s, Amir playing pads): **In 1/2 peak -8.8 dBFS**, so MPC audio -> bay 1/2 -> RME In 1/2 works. The silent clock runs mean the MPC's sequence did not sound on clock (empty / muted sequence or not started ❓), not a cable fault.
- 12-04 MPC clock, 16 bars on Port 2 with a drum sequence loaded (Amir): nothing on In 1/2. Recording trashed.
- 12-04: Amir: MPC MIDI works (counter moves on our clock); MPC timing measurement dropped by Amir ('leave it alone'). Do not reopen.
