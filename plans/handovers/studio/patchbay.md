# Patchbay: handover (proposed 🎸 Studio 16, pending ⚙️ System)

Started 2026-12-03 from the 🎸 Studio parent chat. Amir asked "do u have somewhere docs of my
patchbay?": none existed. Task: document every point (top/bottom, normal mode, gear, channel).

## State
- ✅ `music-tools/gear/patchbay.md`: table per point from Amir's spoken list (12-03), ❓ on all unconfirmed.
- ✅ `music-tools/gear/patchbay-diagram.html`: painted bay + MIDI map. Amir's rule (12-03):
  **always update the diagram** together with patchbay.md. Data sits at the top of the script (BAY, MIDI_*).
- ✅ Read `patchbay-workflow-handover.md` (project root, GPT export, 12-03 03:31): routing history only,
  no as-built map. Not moved.
- Confirmed by Amir: top row = OUT, bottom = IN; bottom 1-12 = RME In 1-12 (1-8 back, 9-12 front);
  6 Polysix, 7 TR-707, 8 RE-303, 9 guitar, 11/12 free patch/print; top 13-16 = RME Out 3-6;
  21/22 Sherman (top out, bottom in); 23 PCM70 mono in. Not via bay: Analog Four (MIDI Polysix, CV ARP, rarely).
- normalled (Amir 12-03, half vs full not tested); 
  PCM70 second point "27" (24?); "Doppler" = Doepfer Dark Time? (hypothesis).
- ✅ MIDI map: every line confirmed by Amir 12-03 (Dark Time? not connected; A4 -> Polysix MIDI + ARP CV, rarely).

- 12-03 photos (4, front only): Neutrik, 24 x 2; tape confirms RME 1-12 (B), RME out 3-4 / 5-6,
  Sherman FB and PCM70 on 23-24 (so "27" = 24). Model hypothesis NYS-SPP-L1 (printed legend).
  Front patches drawn in the diagram (brown/purple = PCM70 out -> RME In 11/12, hypothesis by colour).

## Waiting for
- Nothing for the map. Next ask: Sherman problem.

## Next
- Fill ❓ from photos/answers, update md + diagram in the same turn.
- Then (his asks, separate steps): Sherman problem; system refresh/upgrade ideas as options.

## Ticket updates (for ⚙️ System)
- Propose 🎸 Studio 16 "Patchbay + MIDI map" 🔥 now, 🎃 Claude with 🙋 Amir inputs.
- Possible follow-ups (only if Amir wants): Sherman fault; studio routing refresh options.
- 12-03: 5, 17-20, bottoms 13-16 + 24 = empty (Amir). Model not needed.
- 12-03: Amir flipped the Sherman points (21-22) inside = not normalled. PCM70 23-24 ❓
- 12-03: PCM70 23-24 flipped too (Amir).
- 12-03: 1-4 = MPC L/R, JV L/R confirmed; point 10 empty (RME In 10 = direct XLR).
- 12-03 MIDI: RME Out A -> 4-way Thru confirmed.
- 12-03 MIDI: Thru -> ARP, Digitakt, 707, A4 confirmed.
- 12-03 MIDI: Digitakt Thru -> RE-303 confirmed.
- 12-03 MIDI: RME Out B -> MPC In A confirmed.
- 12-03 MIDI: MPC Out A -> RME In A confirmed.
- 12-03 MIDI: MPC Out B -> JV-1010 confirmed.
- 12-03 MIDI: Polysix Out -> RME In B confirmed. MIDI map complete.

## New asks from Amir (12-03, after the map)
- 🔧 Sherman problem: when the Sherman is connected, a sound comes out of the speakers and RME In 11/12
  show signal. He checked cables and settings. Diagnosing now, one question at a time.
- ⏱️ Latency on some machines (which ones ❓).
- 🔁 Polysix: make sure it is in sync.
- 🎚️ PCM70 <-> RME over MIDI: needs more MIDI cables (shopping list ❓).
- 🧩 Make the setup more flexible / easier: options later, not before the fixes.
- 🚫 TotalMix: he said do not check it (12-03).
- 12-03 Sherman: sound = hum / buzz. Hypothesis: ground loop (not feedback). Test 1 sent: unplug the
  Sherman's input cable only, keep its output in; hum stays or goes?
- ⏸️ Paused 12-03 by Amir ("tmrw"). Resume 📅 04 Dec with the Test 1 result.
- 12-03 research done (text only, no downloads): music-tools/gear/studio-checks-2026-12.md
  (Sherman hum tests 1-4, Sherman + PCM70 MIDI, latency A/B method). Waiting: Amir explains his patchbay
  thinking + TotalMix, then flexible-setup options.
- 12-03: Amir never uses External Instrument, monitor off, listens via TotalMix. Latency plan = negative Track Delay per MIDI track (notes) + MIDI Clock Sync Delay per port (clock).
- 12-03: one-page latency checklist written: music-tools/gear/latency-checklist.md (A notes = Track Delay, B clock = Sync Delay per port, values table). Nothing measured yet.
- 12-03: Amir said yes to the measuring script. Built music-tools/gear/latency/ (own .venv via uv, pinned requirements.txt: mido 1.3.3, python-rtmidi 1.5.8, sounddevice 0.5.6; measure_latency.py list/scan/measure). Mac sees Fireface UFX II (30 in, 44.1k) + MIDI 'USB MIDI Device Port 1/2' (which = Out A / Out B not known, scan will show). Silent 1 s capture test = exact digital zero on inputs 1-12 -> hypothesis: macOS Microphone permission missing for the Claude app (Amir must allow it himself). No MIDI sent yet, nothing measured.
- 12-04 (Amir, voice): RME front MIDI out (he thinks B/2 ❓) -> MPC In 1; MPC Out 1 -> RME back MIDI in; MPC Out 2 -> JV-1010 (works sometimes, sometimes not: to check). Analog Four MIDI **Thru** -> Polysix (for now), so Ableton -> Polysix = Out A -> Thru box -> A4 -> A4 Thru -> Polysix. 'R policy' read as ARP Odyssey ❓: on the Thru box, check it works. md + diagram updated.
- 12-04 (Amir): Polysix MIDI Out -> RME MIDI In on the FRONT panel (plays the Polysix, records MIDI for correction, sends it back; fast idea capture). md + diagram updated.
- 12-04: RME manual v2.2 ch. 5.1 read (PDF text, nothing kept): front = MIDI 2 I/O, rear = MIDI I/O 1. So A = MIDI 1 rear (Thru box out, MPC capture in), B = MIDI 2 front (out to MPC, in from Polysix). Mac names 'USB MIDI Device Port 1/2' = class-compliant driver (ch. 15.1); Port 1 = MIDI 1 is a hypothesis until the scan. 'R policy' = most likely the Polysix (Amir). Diagram labels renamed.
- 12-04 test run: mic access only works via the app's Terminal panel (Bash tool gets digital zero, sandbox on or off). Scan: Port 1 ch 1 -> RME In 6 = Polysix (so Port 1 = MIDI 1 rear); Port 2 nothing; ARP/707/RE-303 silent (not proven broken). Polysix 24 notes: median 11.8 ms, 7.3-17.2 (script not calibrated, outside Ableton). Results in music-tools/gear/latency-checklist.md. Open: MPC/JV on Port 2, ARP, one check recording in Ableton.
- 12-04 scan 2 (all synths on per Amir; script got --note): note 36 Port 1, notes 37 + 60 Port 2, 16 ch each -> again only the Polysix. Noise floors In 6 -82, In 7 -106, In 3/4 -111, rest -116..-118. Next idea (needs his go): send MIDI Start + clock on Port 1 so Digitakt/A4/707/RE-303 run their patterns, read In 7/8.
- 12-04 scan 3: RE-303 was OFF in scans 1-2 (Amir switched it on). Now In 8 floor -116 -> -113 (audio path live); note 48 x 16 ch Port 1 -> still only the Polysix. Clock test still waiting for his go.
- 12-04 scan 4 (all on, volume up): unknown machine on RME In 5 answers Port 1 ch 1/2/4/7/11/13 (~3-4 ms on ch 1/2/4); map says point 5 top empty -> ask Amir. Port 2 still silent (MPC/JV). Polysix 16 notes median 11.2 ms (sd 2.2). In 10 = nothing (-118). In 5 measure only 1/16 heard (gap/decay hypothesis).
- 12-04: In 5 = Digitakt (Amir). Map point 5 top + diagram updated (route bay/front ❓). Digitakt notes ch 1 = 3.4 ms, ch 4 = 3.5 ms, spread 0.6 ms -> script error <= ~0.6 ms, so Polysix 7-16 ms wobble is real (its chain).
- 12-04 scan 5: Digitakt note channels off (Amir) -> Port 1 x 16 ch at -75 dBFS: only Polysix ch 1. Amir heard 'all synths' on the first scan; on RME In 1-12 only In 5 (Digitakt, several tracks) + In 6 (Polysix) ever had hits. Script got --min-db.
- 12-04 clock test (Amir: 'continue'): Port 1 -> only TR-707 (In 7) ran, first hit ~6 ms (hit counting too loose, rough). Digitakt / RE-303 / A4 did not play on clock; Port 2 (MPC) nothing. A4 audio input not on the map.
- 12-04 clock test 2: Digitakt still silent on clock; 707 first hit 6.6 ms, grid median 4.1 (hit counting loose).
- 12-04 clock test 3: Amir says Digitakt + A4 ran, MPC not. Saved levels: In 5 flat -100 during the run (Digitakt audio not on In 5 then?), In 6 Polysix moving (A4 sequencing it?), In 7 707 to -15, In 8 RE-303 tiny. A4 audio on no input. Ask Amir where Digitakt audio comes in.
- 12-04 clock test 4 (4 bars): In 5 flat again while Amir says Digitakt audio = In 5. Waiting on what his TotalMix meter showed.
- 12-04 clock test 5: TR-707 on clock = ~2.8 ms late (20 on-grid hits, 0.4-5.1). Digitakt: channels off so no audio (Amir: 'all good'). Next: MPC clock on MIDI 2.
- 12-04 MPC clock setup (Akai support pages, not the Live II manual itself): Menu > Settings (gear) > Sync tab: Sync Receive = MIDI Clock; MIDI input port MPC A with Sync ticked. Akai: audio recording on the MPC is disabled while it receives MIDI Clock (MTC for that). Waiting on Amir to set it, then clock test on MIDI 2 (Mac Port 2).
- 12-04 MPC clock on Port 2: MPC did not play. Port 2 never worked today. Wrote latency/midi_listen.py (listen only) for a direction test.
- 12-04: Amir fixed swapped MIDI cables; Port 2 still nothing (notes + clock). Correction: clock test 5 had Digitakt In 5 84 hits (first 2.5 ms) -> Digitakt clock needs one re-run (recording was trashed).
- 12-04: Amir: the MPC DID play on the Port 2 clock run. So clock path RME front MIDI 2 -> MPC In works. But RME In 1/2 got no audio (peak -95, floor -108 = quietest inputs). MPC audio is not reaching In 1/2 ❓ (MPC main volume, its output cable, or a front patch in bottom 1/2 breaking the normal).
- 12-04 long runs: Digitakt clock 1.6 ms, 707 2.6 ms, no drift over 64 bars -> MIDI 1 Clock Sync Delay ~ -2 ❓. MPC: no audio on any of RME In 1-30 during clock runs, yet Amir hears it on speakers -> MPC audio path unknown (not via RME In 1/2 now). Recordings trashed.
- 12-04 pad test: 20 s capture while Amir was asked to hit MPC pads: In 1/2 rms -108 / peak -95 (floor). Waiting: did he play and hear it in that window.
- 12-04 pad test 2 (45 s, Amir playing pads): **In 1/2 peak -8.8 dBFS**, so MPC audio -> bay 1/2 -> RME In 1/2 works. The silent clock runs mean the MPC's sequence did not sound on clock (empty / muted sequence or not started ❓), not a cable fault.
- 12-04 MPC clock, 16 bars on Port 2 with a drum sequence loaded (Amir): nothing on In 1/2. Recording trashed.
- 12-04: Amir: MPC MIDI works (counter moves on our clock); MPC timing measurement dropped by Amir ('leave it alone'). Do not reopen.
- 12-04: Amir chose way 1 (Ableton master, he sets Sync Delay -2 ms on Port 1 himself). Steps in latency-checklist.md (names checked in Live 12 manual: Tempo & MIDI Settings / MIDI Ports / Sync Delay; sign not stated there, ear check). Polysix later after re-route; RE-303 clock another day.
- 12-04 17:06: Claude set Live MIDI Clock Sync Delay on Output Port 1 (USB MIDI Device Port 1, RME rear) 0.00 -> -2.00 ms at Amir's ask (computer use). Port 2 untouched. Ear check open. Noticed: Input Port 1 has Sync on (MPC clock returns there) while Output Port 1 Sync is on too; not changed.
