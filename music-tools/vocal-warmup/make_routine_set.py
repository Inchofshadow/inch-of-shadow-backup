"""Build the daily vocal routine as an Ableton Live 12 set: one track per routine step, in order.

Reads (never changes) two of Amir's own sets:
  - Vocal Template - Apollo (In 1).als  -> the 'Guide' MIDI track (Analog Piano) and the 'Lead' mic track (Tuner)
  - Night Voc 3 Rec 2.als               -> one MIDI clip, used only as the XML shape of a clip
Writes: vocal-warmup/Vocal Routine Project/Vocal Routine.als (new file). No return tracks, no plugins:
only Live's own Analog Piano, Utility gain and Tuner from the template tracks.

Arrangement, 100 BPM, 4/4 (1 bar = 2.4 s). One locator per step. Steps and lengths follow DAILY-ROUTINE.md.
Notes are MIDI numbers; Ableton names them one octave lower (60 = C3 in Live = real C4).
Usage: python3 make_routine_set.py
"""
import copy
import gzip
import os
import random
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
APOLLO = os.path.expanduser("~/Music/Ableton/User Library/Templates/Vocal Template - Apollo (In 1).als")
NIGHT = os.path.expanduser("~/Desktop/PROJECTS/Night F Dorian 119/Night Voc 3 Rec  Project/Night Voc 3 Rec 2.als")
OUT_DIR = os.path.join(HERE, "Vocal Routine Project")
OUT = os.path.join(OUT_DIR, "Vocal Routine.als")
BPM = 100
BAR = 4.0  # beats per bar

# (track name, bars, clip name) in routine order; bars at 100 BPM (75 bars = 3 min)
STEPS = [
    ("1 Sirens", 75, "Sirens: lip trill / ng, low-high-low"),
    ("2 Jaw drop", 50, "Jaw drop: mirror, then 5 ahs on the cue"),
    ("3 Twang", 75, "Twang: cartoon voice, then sing it"),
    ("4 1-5-1", 116, "1-5-1 with guide (2x)"),
    ("5 Held ooh", 64, "Chord, note, then hold it 3-4 s (2x)"),
    ("6 Breath plan", 100, "Breath plan: drop your song line here"),
    ("7 Cool down", 50, "Cool down: sirens down, hum"),
]
TARGET_TAGS = ("AutomationTarget", "ModulationTarget", "Pointee")


def load(path):
    with gzip.open(path, "rb") as f:
        return ET.ElementTree(ET.fromstring(f.read()))


def notes_jaw():
    """Bars 25-50: five 1-bar cues on E3 (real), 4 bars apart, to sing an easy 'ah' on."""
    return [((25 + 5 * k) * BAR, BAR, 52, 60) for k in range(5)]


def notes_151():
    """Same as make_warmup.py --pattern 151 (guide): roots C2->D3 (Live names) and back, 2 bars per step."""
    rng = random.Random(151)
    lo, hi = 48, 62
    roots = list(range(lo, hi + 1))
    roots = roots + roots[-2::-1]
    out, t = [], 0.0
    for root in roots:
        for n, d, v in ((root - 12, 0, 78), (root, 70, 68), (root + 4, 130, 64), (root + 7, 185, 72)):
            delay = (d + rng.randint(-8, 8)) / 480 if d else 0
            out.append((t + delay, BAR - 0.05 - delay, n, max(1, min(127, v + rng.randint(-5, 5)))))
        s = t + BAR
        for n, st, ln in ((root, 0, 1), (root + 7, 1, 1), (root, 2, 2)):
            out.append((s + st, ln - 0.05, n, 52 + rng.randint(-4, 4)))
        t += 2 * BAR
    return out, t  # notes, clip length in beats (58 bars)


def notes_ooh():
    """8 steps of 4 bars: rolled chord (bar 1), the note alone (bar 2), silence to hold it (bars 3-4).
    5 middle notes (real G3..D4), then 3 top notes (real Eb4, E4, F4) = the flat zone."""
    out, t = [], 0.0
    for n in (55, 57, 59, 60, 62, 63, 64, 65):
        r = n - 12
        for k, m in enumerate((r - 12, r, r + 4, r + 7)):
            out.append((t + k * 0.15, BAR - 0.05 - k * 0.15, m, 70))
        out.append((t + BAR, BAR - 0.05, n, 80))
        t += 4 * BAR
    return out, t  # 32 bars


def make_clip(tmpl, clip_id, start, length, loop_len, name, notes, color):
    c = copy.deepcopy(tmpl)
    c.set("Id", str(clip_id))
    c.set("Time", fmt(start))
    c.find("CurrentStart").set("Value", fmt(start))
    c.find("CurrentEnd").set("Value", fmt(start + length))
    lp = c.find("Loop")
    for tag, val in (("LoopStart", 0), ("LoopEnd", loop_len), ("StartRelative", 0),
                     ("OutMarker", loop_len), ("HiddenLoopStart", 0), ("HiddenLoopEnd", loop_len)):
        lp.find(tag).set("Value", fmt(val))
    lp.find("LoopOn").set("Value", "true" if loop_len < length else "false")
    c.find("Name").set("Value", name)
    c.find("Color").set("Value", str(color))
    c.find("IsInKey").set("Value", "false")
    kts = c.find("Notes/KeyTracks")
    for k in list(kts):
        kts.remove(k)
    by_key = {}
    for t, d, n, v in notes:
        by_key.setdefault(n, []).append((t, d, v))
    nid = 1
    for i, key in enumerate(sorted(by_key)):
        kt = ET.SubElement(kts, "KeyTrack", Id=str(i))
        ns = ET.SubElement(kt, "Notes")
        for t, d, v in sorted(by_key[key]):
            ET.SubElement(ns, "MidiNoteEvent", Time=fmt(t), Duration=fmt(d), Velocity=str(v),
                          OffVelocity="0", NoteId=str(nid))
            nid += 1
        ET.SubElement(kt, "MidiKey", Value=str(key))
    pne = c.find("Notes/PerNoteEventStore/EventLists")
    if pne is not None:
        for k in list(pne):
            pne.remove(k)
    c.find("Notes/NoteIdGenerator/NextId").set("Value", str(nid))
    return c


def fmt(x):
    return repr(float(x)).rstrip("0").rstrip(".") if float(x) != int(x) else str(int(x))


def main():
    tree = load(APOLLO)
    ls = tree.getroot().find("LiveSet")
    tracks = ls.find("Tracks")
    guide = next(t for t in tracks if t.tag == "MidiTrack" and t.find("Name/EffectiveName").get("Value") == "Guide")
    lead = next(t for t in tracks if t.tag == "AudioTrack" and t.find("Name/EffectiveName").get("Value") == "Lead")
    night = load(NIGHT).getroot()
    clip_tmpl = next(c for c in night.iter("MidiClip") if c.find("Notes/KeyTracks") is not None)

    next_ptr = int(ls.find("NextPointeeId").get("Value"))
    max_track_id = max(int(t.get("Id")) for t in tracks)

    def renumber(el):
        nonlocal next_ptr
        for e in el.iter():
            if e.get("Id") is not None and (e.tag in TARGET_TAGS or e.tag.endswith("ModulationTarget")):
                e.set("Id", str(next_ptr))
                next_ptr += 1

    def ungroup(t, name, color):
        t.find("TrackGroupId").set("Value", "-1")
        t.find("Name/EffectiveName").set("Value", name)
        t.find("Name/UserName").set("Value", name)
        t.find("Color").set("Value", str(color))
        r = t.find("DeviceChain/AudioOutputRouting")
        r.find("Target").set("Value", "AudioOut/Main")
        r.find("UpperDisplayString").set("Value", "Main")
        arm = t.find("DeviceChain/MainSequencer/Recorder/IsArmed")
        if arm is not None:
            arm.set("Value", "false")

    new_tracks = []
    start_bar = 0
    locs = []
    colors = [26, 14, 3, 17, 24, 9, 1]
    for i, (name, bars, clip_name) in enumerate(STEPS):
        t = copy.deepcopy(guide)
        max_track_id += 1
        t.set("Id", str(max_track_id))
        renumber(t)
        ungroup(t, name, colors[i])
        ev = t.find("DeviceChain/MainSequencer/ClipTimeable/ArrangerAutomation/Events")
        for k in list(ev):
            ev.remove(k)
        start, length = start_bar * BAR, bars * BAR
        if name.startswith("2"):
            notes, loop_len = notes_jaw(), length
        elif name.startswith("4"):
            notes, loop_len = notes_151()
        elif name.startswith("5"):
            notes, loop_len = notes_ooh()
        else:
            notes, loop_len = [], length
        ev.append(make_clip(clip_tmpl, 0, start, length, loop_len, clip_name, notes, colors[i]))
        new_tracks.append(t)
        locs.append((start, name))
        start_bar += bars

    mic = copy.deepcopy(lead)
    max_track_id += 1
    mic.set("Id", str(max_track_id))
    renumber(mic)
    ungroup(mic, "Mic (record here)", 13)

    for t in [t for t in tracks if t.tag in ("MidiTrack", "AudioTrack", "GroupTrack")]:
        tracks.remove(t)
    # Drop the template's return tracks: their plugins sidechain from the Vocal group, which is not here.
    for t in list(tracks):
        tracks.remove(t)
    for t in new_tracks + [mic]:
        tracks.append(t)
    for holder_parent in ls.iter("Sends"):
        for h in list(holder_parent):
            if h.tag == "TrackSendHolder":
                holder_parent.remove(h)
    sp = ls.find("SendsPre")
    for k in list(sp):
        sp.remove(k)
    # The template's Main track has 3 switched-off plugins (Volcano 3, ShaperBox 3 x2). Off still adds
    # their delay (VOCAL-GUIDE A1), and this set is for singing live, so they are left out.
    main_devs = ls.find("MainTrack/DeviceChain/DeviceChain/Devices")
    for d in [d for d in main_devs if d.tag == "PluginDevice"]:
        main_devs.remove(d)

    ls.find("NextPointeeId").set("Value", str(next_ptr))
    ls.find("MainTrack/DeviceChain/Mixer/Tempo/Manual").set("Value", str(BPM))
    ll = ls.find("Locators/Locators")
    for k in list(ll):
        ll.remove(k)
    for i, (t, name) in enumerate(locs):
        loc = ET.SubElement(ll, "Locator", Id=str(i + 1))
        for tag, val in (("LomId", "0"), ("Time", fmt(t)), ("Name", name), ("Annotation", ""), ("IsSongStart", "false")):
            ET.SubElement(loc, tag, Value=val)

    os.makedirs(OUT_DIR, exist_ok=True)
    data = b'<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(tree.getroot(), encoding="utf-8")
    with gzip.open(OUT, "wb") as f:
        f.write(data)
    print(OUT, f"{start_bar} bars = {start_bar * 2.4 / 60:.1f} min")


if __name__ == "__main__":
    main()
