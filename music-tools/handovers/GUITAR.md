# Guitar side chat: handover

Written 2026-11-04 from the Samples Audit chat, for the Guitar side chat (a fork of Samples Audit).
Old chat: "Guitar learning focus" (2026-10-02 to 10-17). Its transcript is
`~/.claude/projects/-Users-amir-Desktop-Inch-of-Shadow/81de6cda-49a7-4df3-9679-559fdcee1185.jsonl`.

## The tool: Music Theory Reference
- File: `Inchofshadowcode/music-tools/Music Theory Reference/index.html`. One self-contained file,
  fonts from Google. The folder is its **own small git repo** (no remote). 11-05: the October
  guitar work was committed there (b8825ce, Amir's pick "its own repo"). `Archive.zip` (June copy
  of index.html + theory.js) stays untracked. The parent repo sees all of `music-tools/` as untracked.
- Phone link (private artifact): https://claude.ai/artifact/14cHwebTcq4puFcv5UtJbL
  Republish to the same link after every change.
- Look (10-14): refined "method book" style, bright white page that stays bright in dark mode,
  elegant serif + sans, one deep red for the root. Colors menu: Ink & Oxblood, Prussian & Brass,
  Forest & Rose, Graphite. Sharps/flats use a music-symbol font.

## What it does (built in the old chat)
- Fretboard with tunings, scale degrees, pentatonics, chord shapes, circle of fifths.
- **Follow the chords:** tap a diatonic chord button (no typing chords, Amir said no), and the
  fretboard shows its 5 spots on the neck, low to high, each labelled `Pos N · X shape` +
  `fret a–b · stay / ↑ +3 / ↓ -7` (jump distance from where the hand was). The closest spot is
  picked for you. Chord tones bright, other scale notes faint.
- **+ next spot up / − next spot down:** neighbouring positions in a lighter colour, shared notes
  with a dashed ring.
- **Second guitar:** tuning menu `F B♭ E♭ A♭ C C` (his tuning) and `Drop C · C G C F A D`.
  On the second guitar only `Pos 1–5 + frets` show, no shape names (the top C string breaks the
  CAGED shapes).

## Page order (11-19, Amir)
Controls / Scale / Diatonic chords / Chord detail on top, then **Second guitar (open by default)**,
then Guitar fretboard, Chord shapes, Keyboard, Beatles song, Circle of fifths. Commit 03b68b5,
phone link republished (version 9).

## Arpeggio view on the second guitar (11-19, built on Amir's yes)
- New "Arpeggio" rows in the second guitar card: one button per scale note (shows the chord on it),
  Triad / 7th, and "Arpeggio only", which hides every non-chord note on the neck (remembered on
  reload). Position buttons still work on top. Checked in Drop C: Cm7 = C E♭ G B♭, Fm = F A♭ C.
- Names: arpeggio / chord tones; the practice is chord-tone soloing. Commit after 03b68b5.

## What Amir wants from it
- To jump positions and know the whole neck while playing, not stay in one pentatonic box.
- Inspired by a YouTube video, not a copy of it.
- He said no to: sound/click-to-hear, a note quiz, a backing drone (10-03).

## Deftones tunings (10-14), sources: Premier Guitar interview, Songsterr, sharinglungs fan forum
- White Pony: drop C (Stephen), most trusted. Around the Fur: mostly drop C#.
- From the self-titled album on, Stephen plays 7/8-string tuned much lower; drop C there is Chino's part.
- No band source lists tunings song by song: check the tab and the recording per song.

## From the Samples Audit chat
- Neural DSP presets: `/Library/Audio/Presets/Neural DSP/<Archetype>/User/`
  (Petrucci X 4, Nolly X 18, Cory Wong X 10 on 11-04). The first bytes of a preset file name the
  plugin; the displayed name is the internal `name` field.

## Rules that apply
- **Never use Wikipedia** for music or gear facts: interviews, tabs, musician forums instead.
- Verify before advising; mark unsure facts with ❓.

## Ticket updates (for ⚙️ System to merge into tickets.json)
- 🎸 Studio 9 (new, ST-): "Commit `music-tools/Music Theory Reference/` to git" -> DONE 2026-11-05.
  Committed in the folder's own repo (b8825ce), not the parent repo, per Amir. Archive.zip left untracked.

## Tone library project (started 12-04, new Jazzmaster)
- Goal: clean sounds (Disintegration direction, not punk) + bass (Cure, Tool) + Deftones cleans; heavy is covered by Nolly.
- Method agreed: per album, real gear from interviews/forums (no Wikipedia), marked documented / ❓ / recreation;
  max 3 TONE3000 captures each; Amir A/Bs them on one DI take at matched level, keeps 1, saves the Ableton rack himself.
- Kept from the first list: 1 Cure Disintegration, 2 Slowdive Souvlaki, 3 Cocteau Twins, 6 Deftones cleans, 7 APC Mer de Noms.
- TONE3000 search (12-04, built-in browser; text fetch shows nothing, results render client-side):
  0 tones named for The Cure, Placebo, Interpol, Lebanon Hanover, Lana Del Rey, Foals, DIIV, Radio Dept, Sonic Youth,
  bdrmm, Beach House, Depeche Mode. Named hits: Deftones 18 (IR pack 1995-2012, JMP-1 packs, Carpenter rigs,
  White Pony 4x12 IR), Tool (Adam Jones tones, Diezel VH4, Chancellor bass GK 2001RB clean/dirty), Radiohead
  (In Rainbows mix-ready, Shredmaster), Opeth (TMS Opeth), Steven Wilson (Badcat Lynx 50), JC-120 18 captures.
  Lesson: the site is named by GEAR, so search the player's documented gear, not the band.
- 12-04 second pass, 50 player + album names: real hits only Stephen Carpenter (7: JMP-1 + ADA MP-1 rigs, White Pony IR),
  Kevin Shields (Fender Shields Blender, Shredmaster), Lateralus/Aenima (Adam Jones tone), In Rainbows, White Pony /
  Diamond Eyes / Koi No Yokan (Deftones IR pack 1995-2012). 0 for Gallup, Molko, Olsdal, Kessler, Chino, Howerdel,
  Akerfeldt, Jonsi, Sonic Youth, Halstead, Guthrie, Hook, Sergeant, Chameleons, Pornography, Seventeen Seconds, Souvlaki,
  Mer de Noms. "jazzmaster" = 7 tones that mention it (JC-77, Twin Reverb, '62 Blonde Bassman, Tascam Porta02).
  Other hits (Martin Gore, Johnny Marr, Paul Banks, Porl Thompson, David Roback) are word matches, not the players.

### Dossier 1: The Cure, Disintegration (1989), 12-04
Gear (sources: Mixdown "Gear Rundown: Robert Smith" 2026, citing Guitar World ~2004; Guitar.com "Genius Of" 2022 is login-walled):
- Amps: Vox AC30 + Orange AD30 + Selmer Zodiac Twin 30 on Disintegration and Wish = documented (Guitar World via Mixdown).
  Peavey Ultra head + 4x12, mids off, treble up = ❓ (Guitar.com, seen only in a search snippet). JC-120 = documented for
  Seventeen Seconds/Pornography, NOT this album (Disintegration claim only from fan/tone sites).
- Guitars: Fender Bass VI on "Pictures of You" drone part = documented (Mixdown). Jazzmaster = early albums, not this one.
- Effects: Boss CH-1 chorus + BF-2 flanger = his main 80s/90s pedals (Mixdown, not album-specific). DD-3 = ❓.
  Chorus/flanger/delay cannot be NAM-captured: use plugins after the amp capture.
- Porl Thompson, Simon Gallup on this album: no documented gear found (forums only: Gallup Stingray ❓).
TONE3000 picks (max 3, not auditioned):
  1. Selmer Zodiac Twin 30 pack (al122804, Amp+Cab) /tones/selmer-zodiac-twin-30-pack-38719 (the only one on the site)
  2. RR AC30 TB (RobyRocks, Amp+Cab, 43.5K) /tones/rr-ac30-tb-75774
  3. Orange AD30 w/ custom IR (jakegideon, Amp Head) /tones/orange-ad30-w-custom-ir-2627
Reddit: blocked for search tool, built-in browser and text fetch (12-04).
- 12-04 added by Amir: She Past Away, Drab Majesty, Wild Nothing, Editors, Mogwai (clean-tone dossiers, in this order).
  Still open from earlier: Slowdive, Cocteau Twins, Deftones cleans, APC, Tool bass (Chancellor GK 2001RB found), Cure bass (Gallup undocumented).

### Dossier 2: She Past Away (Volkan Caner), 12-04
Gear (Equipboard, compiled from live videos/photos; no gear interview found; studio rig unknown):
- Fender Jazzmaster (also a Squier Vintage Modified Strat). Fender Hot Rod Deluxe 112 (seen in a 2014 live video).
  Roland JC-120 = ❓ (listed, source unclear). Pedals seen live: Boss BF-2 flanger, Ibanez CS9 stereo chorus, Boss FS-5U for tap tempo.
- Albums use programmed synth bass, not bass guitar (Caner, ReGen Magazine interview).
TONE3000 picks (not auditioned):
  1. Fender Hot Rod Deluxe III Clean Channel (tompi001, Amp+Cab) /tones/fender-hot-rod-deluxe-iii-clean-channel-103418
  2. Fender Hot Rod Deluxe III Normal Ch V2 (kosmicaudio, Amp Head) /tones/fender-hot-rod-deluxe-iii-normal-ch-v2-5852
     + IR Hot Rod Deluxe Cabinet Celestion G12P-80 (dahmanmusic) /tones/hot-rod-deluxe-cabinet-celestion-g12p-80-6003
  3. Roland JC 120B Jazz Chorus (TONE3000 official, Amp+Cab, 93K) /tones/roland-jc-120b-jazz-chorus-10912 (for the ❓ JC claim)
  Chorus (CS9) + flanger (BF-2) = plugins after the capture.

### Dossier 3: Drab Majesty (Deb Demure), 12-04
Gear (Reverb.com interview ~2022, Deb's own words; guitarguitar interview; rigs change over years):
- Chorus: Boss Dimension C (DC-2) main, replaced Boss CE-2; often with an Ibanez stereo flanger; also Ibanez DS505 stereo chorus.
- Amps: dry signal from the Dimension to a Fender Princeton; delays to two Peavey Classic 50s + a Peavey Classic Chorus 212.
- NO guitar reverb: space comes from merged delays, e.g. 1/4-note-triplet ping-pong between two amps + a fast 1/16 delay, tap tempo.
- Guitars: 1992 Fender Duo-Sonic (Seymour Duncan Antiquity, 13-gauge strings) on early records; Lollar Strat; Yamaha Pacifica.
TONE3000 picks (not auditioned; no Classic Chorus 212 capture exists):
  1. Peavey Classic 50 combo 2x12 2003 (ljedmitry, Amp+Cab) /tones/peavey-classic-50-combo-2x12-2003-67744
  2. '65 Fender Princeton with Various Mics (TONE3000 official, Amp+Cab, 13.4K) /tones/65-fender-princeton-with-various-mics-42319
  3. 1976 Fender Princeton Reverb Silverface (TONE3000 official, Amp+Cab) /tones/1976-fender-princeton-reverb-silverface-6532
  Ableton: split rack = dry Princeton chain + wet chain (chorus > flanger > two delays) into Classic 50; no reverb.

### Dossier 4: Wild Nothing (Jack Tatum), 12-04
Gear (interviews: MusicRadar, Happy Mag ~2018, Reverb video; Gemini 2010 was a dorm-room ProTools record, gear undocumented):
- His usual clean tone in his words: a Fender (Strat or Tele) into a Fender Twin or a Roland JC-120, with chorus and delay.
- Life of Pause: Strat on nearly every song, many parts through a Roland RE-501 Chorus Echo; A/DA flanger used gently as a chorus.
- Touring board: Boss CE-2 chorus, Boss BF-2 flanger, EHX Oceans 11 reverb, EarthQuaker Hoof fuzz.
TONE3000 picks (not auditioned):
  1. Fender Twin Reverb '67 (clean captures) (ronkiballe, Amp+Cab) /tones/fender-twin-reverb-67-clean-captures-94526
  2. Fender '65 Twin Reverb Reissue 2x12 (Auto Guitar Rig, Amp+Cab, 44.8K) /tones/fender-65-twin-reverb-reissue-2x12-combo-89797
  3. Roland JC 120B (TONE3000 official) = same file as She Past Away pick 3.
  Extra colour: Roland Space Echo RE-201 (rogerkl, Outboard NAM, 37K) /tones/roland-space-echo-re-201-85267 (tape-preamp colour only;
  the echo itself must be a delay plugin).

### Dossier 5: Editors (Chris Urbanowicz), 12-04: NO PICKS
- Documented: black-and-white Rickenbacker in The Back Room era (drummer Ed Lay, MusicRadar "Career in Gear" 2015).
- Amps/effects: not documented anywhere readable. Forum only (Harmony Central): Rickenbacker 620, overdrive, tremolo,
  delay, "Marshall JTM800" (❓, probably JCM800). Equipboard: Big Muff, HOG 2, Deluxe Memory Man (no album).
- No TONE3000 picks: any amp would be a guess. The Rickenbacker jangle is the guitar, which a capture cannot add.

### Dossier 6: Mogwai (Stuart Braithwaite), 12-04
Gear (MusicRadar "Career in Gear" 2018, Guitar.com, Guitar World 2021, Premier Guitar):
- Amps: "always used a Twin", with a Marshall beside it (JCM900 per Guitar.com, a pair of Twins + JCM900). Older: Mesa Dual Rectifier,
  Orange (blog, ❓). Super Reverb = only via a Fender Tone Master Pro preset article (❓ for records).
- Guitars: Telecaster with a Seymour Duncan mini-humbucker in the middle; a Fender American Pro Jazzmaster on most of
  "As The Love Continues" (2021, Guitar World) = same family as Amir's guitar.
TONE3000 picks (not auditioned):
  1. Fender '65 Twin Reverb Reissue = same file as Wild Nothing pick 2.
  2. Fender Super Reverb 1977 (TONE3000 official, Amp+Cab, 207.7K) /tones/fender-super-reverb-1977-19 (❓ link to records)
  3. Marshall JCM900 SL-X (kaijustudios, Amp+Cab) /tones/marshall-jcm900-sl-x-99813 (the loud side; blend with the Twin)

### Pattern after 6 dossiers (12-04)
Core clean set that keeps returning: Fender Twin, Roland JC-120, Vox AC30, Fender Princeton/Hot Rod; chorus (Boss CE-2/CH-1/DC-2) +
flanger (BF-2) + delay as plugins. Open: Slowdive, Cocteau Twins, Deftones cleans, APC, Tool bass, Cure bass.

### Third TONE3000 search pass (2026-12-04, 37 names, real named hits only)
- ✅ Gilmour / Pink Floyd: 33 + 18 hits. David Gilmour 5 A.M., On an Island, Faces of Stone, I Put a Spell on You collections; Pink Floyd Comfortably Numb (9.4K), Time Studio Dry, Comfortably Numb DSOT Dry, Another Brick Pt2; Hiwatt Custom 100 DR103 1974 head (16.9K).
- ✅ Corgan: Grace Billy Corgan Signature 100W amp+cab (5.3K), Carstens Grace 100 (amp+cab, head). Fuzz side = Big Muff captures.
- ✅ QOTSA / Homme: "Queens of the Stone Age" cab IR (2.9K); Ampeg VT-40 1974 matched on description (❓ until read).
- ❓ Jeff Buckley: only "Crab 63' Vibroverb Clone" (description match).
- ❓ U2 / Edge: only AC30 gear, no named Edge collection.
- Heavy, skip: Katatonia Brave Murder Day, Cantrell (Bogner Shiva), Chevelle (Triple Rec), Failure (Uberschall).
- Zero or false matches: Joy Division, New Order, Bauhaus, Siouxsie, Sisters of Mercy, Killing Joke, The Smiths, NIN, Massive Attack, Portishead, Twin Peaks, Soundgarden, Hum, Muse, Bellamy, The National, Anathema, Cigarettes After Sex, The xx, Mazzy Star, Chromatics, Crosses, Team Sleep.
- Low (asked 12-04): 0 named hits (sparhawk, alan sparhawk, mimi parker, low slowcore, Double Negative, Things We Lost in the Fire; "low band" and "slowcore" = word matches only). Route = gear dossier like The Cure.

### Dossiers 7-12 (2026-12-04, Amir away; picks = max 3, his A/B decides)
Rule for all: chorus/flanger/phaser/delay/rotary = plugins after the capture. Pedal capture + amp capture = two NAM instances in series.

**7 Corgan, Siamese Dream (he wants the Big Muff ones)**
- Documented (Corgan quotes via Reverb News / kitrae): Bat Strat -> Op-Amp Big Muff (late-70s V4) -> Mu-Tron Bi-Phase -> 1984 JCM800 2203 with KT88s ("Soul"), Muff into the LOW input, master full, preamp barely up, treble 3-4. '64 AC30 on many tracks. EHX Nano Op-Amp reissue (2017) designed with Corgan.
- The Grace Billy Corgan Signature capture = his modern high-gain amp, NOT Siamese. Skip.
- Picks: (1) Electro-Harmonix Op-Amp Big Muff, OutmodedElectronics, 15.15K, 70 captures of the Nano reissue: /tones/electro-harmonix-op-amp-big-muff-37818 ; (2) Marshall JCM 800 2203 flat, all gain stages, 68.9K (use a LOW gain G1 capture = his low-preamp trick, hypothesis; EL34 not KT88): /tones/marshall-jcm-800-2203-1071 ; (3) alt Muff: EHX OpAmp Big Muff, fatdracula, 3.8K, 3y old (check A1/A2): /tones/electro-harmonix-opamp-big-muff-1574

**8 Gilmour ("depends what")**
- Documented: Hiwatt heads (Custom 50 x2 on RTL tour, DR103 classic), old Fender Twin + Hiwatt combo + Yamaha rotary on RTL (MusicRadar quote); Tube Driver = main drive since 1993; Big Muff not on RTL (his words).
- All frank67 collections = LEAD tones through a HiTone DG50 (Hiwatt-style) + custom IR. None clean.
- Picks by job: clean = Hiwatt Custom 100 DR103 1974, 16.9K (VOL3 Bright / VOL5): /tones/hiwatt-custom-100-dr-103-1974-6233 ; lead = Pink Floyd Comfortably Numb Tone Collection, 9.4K: /tones/pink-floyd-comfortably-numb-tone-collection-98053 ; Tube Driver lead (On an Island era) = /tones/david-gilmour-on-an-island-tone-collection-98561

**9 Low (Sparhawk)**
- Documented: "smaller amps, a Carr Mercury, Fender Vibroverb, or just a Champ"; likes a large dark tone on the edge of breakup (QRD). Later Magnatone 432 (Vintage Guitar), Pro Junior / Twin live (Premier Guitar). No session gear for specific albums found.
- Picks: (1) 1964 Fender Vibroverb AA763, Tone Junkie, 14.35K, edge of breakup: /tones/1964-fender-vibroverb-aa763-80770 ; (2) Carr Mercury V + Creamback, clean/crunch (small uploader, 355 dl ❓): /tones/carr-mercury-v-creamback-39923 ; (3) recreation: Magnatone Super 59 Mk II (not his 432 model): /tones/magnatone-super-59-amp-pack-703

**10 Deftones cleans**
- Carpenter's clean channel is NOT documented anywhere I found. Rig by era: JMP-1 preamp (White Pony to Diamond Eyes per capture maker), Axe-Fx later. Phaser for texture.
- Picks (recreation): (1) Marshall JMP-1 factory presets, 3.4K, has "03 Cleeeeen": /tones/marshall-jmp-1-factory-presets-52855 ; (2) Deftones IR pack 1995-2012 (per-album IRs), 8.8K: /tones/deftones-ir-pack-1995-2012-93430 ; (3) JMP-1 1991 with one clean capture: /tones/marshall-jmp-1-1991-100350

**11 Tool bass (Chancellor)**
- Documented (Premier Guitar, Guitar World, whichbass): Wal 4-string, GK 2001RB heads, Demeter VTBP-201 preamp (clean path DI), Mesa 4x12 + 8x10; Turbo Rat for dirt.
- Picks: (1) GK 2001RB Clean/Dirty matched to the PG Rig Rundown, 1.3K: /tones/tool-bass-justin-chancellor-cleandirty-gallien-krueger-2001rb-108467 ; (2) Demeter VTBP-201 preamp (+ 8x10 IR version): /tones/demeter-vtbp-201-43845 ; (3) skip "Pneuma bass tone" (Ampeg + Warwick = not his rig).

**12 Bass players (named search = 0 for Gallup, Hook, Chi Cheng, Sergio Vega, Colin Greenwood, Carlos D, Paz Lenchantin, Severin, David J, Oliveri)**
- Chi Cheng ✅ best documented (2003 interview): P-Bass -> 2x Ampeg SVT-2 Pro + 8x10, SansAmp PSA-1. Captures exist: /tones/ampeg-svt-2-pro-5728 , /tones/tech-21-sansamp-psa-1-1993-guitar-bass-preamp-86870 (details not read yet).
- Peter Hook ❓: Hiwatt Custom 100 head (2014 interview cited second-hand), Yamaha BB1200, Shergold 6-string w/ chorus/flanger. Hiwatt DR103 captures exist (guitar-made).
- Gallup ❓: StingRay + Peavey/Ampeg per forums only; Bass VI via Peavey Ultra per Guitar.com (paywalled). Peavey Ultra 60w pack has a clean channel: /tones/peavey-ultra-60w-oldie-but-goodie-pack-4971

### A1/A2 check (2026-12-04, all 32 picks in this file)
- Every NAM pick has A2 models ("Download all A2" on its page; most offer A2-Full + A2-Lite per model, TONE3000 converts old uploads). RR AC30 TB = 2 A2 models uploaded directly. So the free TONE3000 plugin loads all of them.
- IR only (no NAM, load in a cab/IR slot): Deftones IR pack 1995-2012, Hot Rod Deluxe G12P-80 cab.
- Accuracy note (ESR, lower = closer to the real gear; worst model per pack): most < 0.03. Looser: Peavey Ultra 60w pack up to 0.17, SansAmp PSA-1 0.096, Op-Amp Muff 37818 0.056, JMP-1 presets 0.055, HRD III clean 0.053, '65 Princeton 0.049. Prefer A2-Full and the low-ESR model when two sound alike.

### Dossiers 13-17 (2026-12-04, asked: Colin Greenwood, Paz Lenchantin, Carlos D, David J, Stone Roses)
Named search = 0 for all five (only gear route). All picks below are A2 unless marked IR.
**13 Colin Greenwood (Radiohead bass)**: P-Bass ('73 white, '63 sunburst). GK 800RB live 1997-2003; Ampeg B-15 mic'd in studio (forum ❓); Ampeg GV22 for overdriven bass (no capture exists); SansAmp Bass Driver + Lovetone Big Cheese (2019 list).
- Picks: Ampeg B-15 Fliptop (official TONE3000, 15.7K, ESR<=.038): /tones/ampeg-b-15-fliptop-26828 ; GK RB800 Arlington Audio, 19 gain steps, 12.5K (description names Radiohead): /tones/gallien-krueger-rb800-070-2694 ; SansAmp Bass Driver, 34K: /tones/tech21-sansamp-bass-driver-31010
**14 Paz Lenchantin (A Perfect Circle, Pixies bass)**: '65 P-Bass "Sunflower" -> Ampeg SVT-CL + 8x10, SansAmp DI; Mesa Walkabout on small stages; went direct into the Ampeg on Beneath the Eyrie (Bass Magazine).
- Picks: Ampeg SVT CL into 8x10 clean, full rig, ESR .008: /tones/ampeg-svt-cl-into-ampeg-8x10-109749 ; SansAmp Bass Driver (above) ; Mesa Walkabout DI out, 5 gains: /tones/mesa-walkabout-71653
**15 Carlos D (Interpol bass)**: black Jazz Bass played with a pick, low E to D, Ampeg SVT-CL + 810E, no pedals (Mixdown).
- Picks: SVT CL into 8x10 (same as Paz) ; SVT CL gain stages, 30K, needs own 8x10 IR: /tones/ampeg-svt-cl-gain-stages-84925 ; SVT-VR Classic Hi/Lo inputs: /tones/ampeg-svt-vr-classic-55132
- Avoid /tones/ampeg-svt-cl-bass-head-45809 (one model ESR 0.51).
**16 David J (Bauhaus bass)**: no interview source found ❓. Forum list = fretless '72 P-Bass + Ampeg SVT-4 Pro + 8x10 (modern era). Bela Lugosi's texture came partly from Daniel Ash's amp + dub echo.
- Low-confidence pick: Ampeg SVT 4 Pro clean full rig, 6.4K: /tones/ampeg-svt-4-pro-29376 . Dub echo = delay plugin.
**17 The Stone Roses**: John Squire (guitar) debut = Fender Twin Reverb with JBL D120F speakers (Guitar World quote via GuitarGangsters) + Strat / Gretsch Country Gentleman, Ibanez chorus/OD; Mesa Mark IIC from ~1988-89. Mani (bass) = Rickenbacker 4005, DI + mic'd Ampeg SVT.
- Squire picks: 1976 Twin Silverface with original JBL D120F (exact speaker match), 4.3K, ESR .006: /tones/fender-twin-reverb-silverface-76-w-jbl-d120f-35841 ; '73 Twin silverface clean/early breakup: /tones/1973-fender-twin-reverb-silverface-74126 ; Mesa Mark IIC+ Essentials (has a clean): /tones/mesa-boogie-mark-iic-essentials-pack-2561
- Mani pick: SVT CL into 8x10 (shared). The Rickenbacker part of the sound is the bass itself, no capture.

### Source check (2026-12-04): I read the real pages myself, not search summaries, not Equipboard
- ✅ Corgan (kitrae.net, quotes Corgan): V4 op-amp Big Muff -> low-sensitivity input of a 100W JCM800, master full, preamp barely on, treble 3-4; amp modded to KT88 for clean headroom.
- ✅ Gilmour (MusicRadar, RTL era): old Fender Twin, ~50W Hiwatt combo, Yamaha rotary; no Big Muff on RTL or On An Island; Tube Driver with a compressor.
- ✅ Chancellor (Premier Guitar Rig Rundown + Guitar World list): GK 2001RB clean + dirty heads, Demeter preamps for FOH, Mesa 8x10 / 4x12.
- ✅ Chi Cheng (Bass Guitar 2003 via deftonesworld): 2x Ampeg SVT-2 Pro, 2x 8x10, SansAmp PSA-1, same rig studio and stage. Premier Guitar adds SansAmp GT2.
- ✅ Paz (Bass Magazine): "SansAmp DI through my Ampeg SVT" + Precision; SansAmp with A Perfect Circle too. (SVT-CL model + Walkabout = from search summary only ❓)
- ✅ Carlos D (Mixdown 2026): black Jazz Bass, SVT-CL into SVT-810E, live. (Pick + no pedals = not on the page ❓)
- ✅ Colin Greenwood (Bass Magazine 2019): "plug into an Ampeg SVT head"; list = SVT-VR, SVT 810, B-15RW, Ashdown ABM 300, Big Cheese, SansAmp. ❓ GK 800RB 1997-2003 = not in this interview (fan sites only).
- ✅ Stone Roses (Produce Like A Pro, on John Leckie's sessions): Squire = Gretsch / '60 Strat into a 1982 Twin Reverb, Fuzz Face, TS-9; Mani = Rickenbacker 4005, DI + AKG D12 on an Ampeg SVT, Laney early on. GuitarGangsters quotes a Guitar World question: "a Fender Twin with JBL speakers for the first Roses album"; it says TWO Twins.
- ✅ Peter Hook (Mixdown, quoting a 2014 MIP interview): HiWatt 100 + Vox TB18 cab, copied from JJ Burnel (The Stranglers). First amp = Sound City 120 + 18" (Premier Guitar).
- ✅ Sparhawk NOW (Premier Guitar 2025, solo era): 1960s Silvertone amp, Pro Junior (small), Twin (large), Danelectro; Onward, Mood, Tensor, Octane 3. ❓ "Carr Mercury / Vibroverb / Champ" = QRD quote seen only via Equipboard; QRD site is offline, Vintage Guitar blocked (403).
- ❓ David J: still no primary source.
- Change to picks: Low gets a 4th option = Silvertone (PG 2025 lists a 60s Silvertone amp); the Vibroverb stays but drops to ❓.

## Tone folders page (2026-12-04)
- candidates.html rebuilt as "Tone folders": band folder > album preset > ONE chain (pedal optional, one amp, IR only for heads, plugins). Published to slug 83d50142 (version 1796402475-0c92). Amir reviews before any further change.
- Pick rule shown on page: same amp the player named > full rig over head > lower ESR > downloads. No reviews, no listening.
- Capture types read 12-04: full rig = Zodiac, AC30 TB, HRD III clean ch, JC-120B, Princetons, Classic 50, Twin '65 RI, Twin '67, Super Reverb, Vibroverb, Carr, Twin JBL, Twin '73, JMP-1 1991, JMP Super Lead 87031, Vibro-King, SVT-2 Pro, B-15, SVT-CL 8x10, Hiwatt 100 89256, SVT-4 Pro, JCM900 SL-X 99813, JCM800 2203+4x12 89825 (new, 6 models, ESR <= .0027). Heads = Orange AD30, HRD III Normal V2, Hiwatt Custom 100, Magnatone, JCM800 1071, JMP-1 presets, Naylor, Mark IIC+ 41228, GK 2001RB Chancellor, Demeter, SVT-VR, RB800, SVT-CL gain stages, Peavey Ultra, Walkabout.
- New IRs: Hiwatt 4x12 Fane 1684; Celestion Alnico Cream 6473; Ampeg 8x10 collection 45241; Marshall 1960 G12M 96222. New pedals: TS9 86314 (96K), BK Butler Tube Driver 44767, DIY Ge Fuzz Face 93697.
- Placebo (primary pages): Guitar.com Genius Of WYIN, producer Steve Osborne: Molko = JCM900 + Orange + Fender Twin, switched in mix; Jaguar "Goddess"; tuning F A# D# G# C C; Olsdal Bass VI; two Ampeg SVT rigs. MusicRadar 2013 (Loud Like Love): Olsdal Thunderbird + Jazz, "still using the Ampeg", guitar = Les Paul into JCM800. Guitar World + Gitarre & Bass 2022 (Never Let Me Go): Precision, Ampeg SVT top + box; Jazz on first three LPs. Not confirmed: RAT/Mutron/Quadraverb list, 6100 before JCM900, AP 1999 Roger Mayer Voodoo (via HappyMag).
- Howerdel / Mat Mitchell / McJunkins facts: see the page sources (MusicRadar, PG 2017/2022, AltWire 2016, GW 2022, Elektron 2017).

## Tone folders v3 + v4 (2026-12-04)
- Rule from Amir: keep EVERY piece of the player's own chain (no removing gear); "one amp" = never mix in gear from other players. A second amp only when that player runs two side by side (amp2). Star = full chain; else a "Missing:" list with why.
- Rule from Amir: when only the brand is known, pick the most likely model and flag it as a guess (Molko's Orange = 70s OR120 orange-or120-amp-head-cab-6694; Mat Mitchell's blend Marshall = JCM800 89825).
- Cure (primary): Guitar Player April 2000 "Guitar Gardens" (transcript on musicfanclubs.org): Bass VI chain unchanged since Faith 1981 = Boss digital delay (all knobs 12, time ~800 ms) + Boss chorus (rate 10, depth 2 o'clock) + noise gate -> early-80s Peavey Ultra 120 head + Peavey 412S; amp mid 0, bass 5, treble 10, presence 5. Bloodflowers: Chet Atkins semi + Gretsch Falcon, Ampeg VL503 (clean) + Line 6 Flextone Plus (dirty), mic'd and blended; neither on TONE3000. Guitar Player: Jazzmaster with Woolworth Top 20 pickup, whole of Three Imaginary Boys (amp not documented). Mixdown: Jazzmaster on Seventeen Seconds/Faith/Pornography; JC-120 "heard" on 17s + Pornography (ear only); AC30 + Orange AD30 + Zodiac on Disintegration AND Wish (citing GW); 80s-90s board CH-1, SD-1, BF-2, PN-2, Crybaby. GW + Gearnews 2024 live: 2x Roland Cube-80GX, Cube 60-XL for UltraCure VI, Boss SD-1/BD-2/GE-7/PH-3/BF-3.
- CORRECTION: the Peavey Ultra was Robert Smith's Bass VI amp, not Simon Gallup's (forum mix-up). Gallup preset removed; nothing confirmed for him.
- Deftones SNW (primary): Total Guitar 2010: JMP-1 preamp + EL34 power amp (9200) for the whole decade, one Rocktron rack effect. Premier Guitar: SNW = 7-string, bottom string dropped to F#. Capture: marshall-jmp-1-1991-100350 (full rig, Clean / OD1 models).
- Radiohead In Rainbows (fan archive thekingofgear.com, photos + tech Plank's posts = NOT confirmed): Jonny = Tele Plus -> Roland Space Echo -> 1953 Champ 5C1 (only the Champ mic'd), clean on 15 Step / Weird Fishes, overdrive + Space Echo on Bodysnatchers / House of Cards; also 1998 AC30TB, Godrich's Orpheum. Thom's Bodysnatchers rhythm = guitar straight into the desk. Capture: profrossi-fender-champ-5f1-crunch-41341 (Clean / crunch). No 5C1 capture.
- Published version 1796403241-2f9b: 37 presets, 9 starred.

## Chino + Chi, Saturday Night Wrist (2026-12-04, version 1796403563-4f7d, 40 presets)
- Chi (primary): Bass Player Feb 2007 (via Yahoo/GW reprint): almost all on 4-string; Tele bass EADG or a whole step down; P-bass down as much as two steps. Amp not named for SNW -> 2003 rig (SVT-2 Pro + PSA-1) used, flagged.
- Chino (primary): Yamaha All Access (Ezrin era, pre-SNW): Yamaha PAC1511MS Mike Stern Pacifica; "just some delay and a bit of chorus"; amp not named. Premier Guitar 2016 (Gore): studio = live rig, Rivera Knucklehead Tre Reverb + Rivera 4x12 V30, MXR Carbon Copy, Boss DC-2, Eventide H9. MusicRadar rig tour 2016: 1996 SG for everything, Rivera Tre Reverb EL34, Orange Dual Terror UK backup, 2x Carbon Copy, EHX Memory Toy (warp on Rosemary), DC-2, Rivera Rockcrusher DI. White Pony: he forgot (SG or one of Stephen's Jacksons). Diamond Eyes / Koi No Yokan / Ohms / Private Music studio rig: nothing found.
- TONE3000: Rivera Knucklehead Tre pack 2731 = 40 gain-channel models, NO clean. Clean stand-in = rivera-kr7-head-2021-80116 Ch.1 + IR the-legend-celestion-vintage-30-4x12--1679 (19.2K). Alt: orange-dual-terror-30w-50497.

- 12-04 In Rainbows Drive preset changed (Amir: clean and drive looked identical): Boss SD-1 82811 -> RR AC30 TB 75774, per fan archive gear lists for Scotch Mist 2007 / From the Basement 2008 Bodysnatchers (Tele Plus bridge, SD-1, 90s AC30). Bodysnatchers tuning: low E to D.

- 12-04 Chino SNW amp = PUZZLE GUESS (Amir asked): Orange user before Rivera; Equipboard lists Orange AD140 HTC + Thunderverb 50/PPC412 (Orange article, 2013 photo) + Strat in Hole in the Earth video. Pick: orange-ad30-w-custom-ir-2627 "Ch1 Cleanest" + IR orange-ppc412-straight-multi-mics-70608. Saved locally, NOT published: Amir is still marking keeps.
- Keeps check 12-04: db picks/notes collections EMPTY; his marks live only in his browser localStorage (tf_marks/tf_notes). Republish keeps preset ids, so marks should survive, but they are not synced to Claude.

### Publish 2026-12-04 17:11
- Amir: "Done, publish". Published version 1796404312-a299 (Chino SNW puzzle guess: Orange AD30 Ch1 Cleanest + PPC412 IR).
- Sync db `picks` was still empty at publish time: his Keep/Maybe/Drop marks live only in his browser (localStorage tf_marks/tf_notes). Preset ids unchanged, so the marks survive the republish. No copy of his keeps on our side yet.

### Downloads + reviews re-check (2026-12-04)
- All 51 captures read + 45 same-gear searches. Result file: tone-library/recheck-2026-12-04.md.
- 3 swap proposals (SD-1 87914, Op-Amp Muff 37818, Ge Fuzz Face AC128 96791); rest kept. No negative reviews. Page not changed, waiting for Amir's pick.
- Amir: "Yes, all 3". Applied + published version 1796405278-0a10: SD-1 87914 (cure-dis-d, rh-ir-d), Op-Amp Muff 37818 on sp-sd (old 1574 moved to alt), Ge Fuzz Face AC128 96791 on sr-d. Model counts from the search cards (9 / 35 / 11).

### Chains downloaded to the Mac (2026-12-04)
- TONE3000 API secret key in Inchofshadowcode/.env as TONE3000_SECRET_KEY (Amir pasted it). Read-only test OK.
- Amir: "Yes, download all". Script: tone-library/download_chains.py (reads candidates.html + .env; --dry-run lists folders).
- Result: ~/Music/Tone Library, 40 chain folders, 63 slot folders (NN Pedal/Amp/Cab IR - Gear), 462 files (411 .nam, 51 .wav), 128 MB. Every .nam parsed as JSON, every .wav has a RIFF header, no empty files/folders.
- In the plugin: each slot folder = "Load Folder" = one multi-model block. Presets not built yet; the user preset folder appears once Amir saves the first preset.

### 40 presets built in the TONE3000 plugin (2026-12-04)
- Built by Claude via computer use in Ableton (TONE3000 plugin v0.0.12), on Amir's "i want u to do all".
- Presets: ~/Library/Application Support/TONE3000/Presets/<Band - Album - Sound>.t3kpreset (bass ones start "Bass - "). 40 files, model counts per preset match download-list-2026-12-04.md.
- The plugin copies every loaded model into ~/Library/Application Support/TONE3000/LocalModels, so presets do not depend on ~/Music/Tone Library.
- Preset format is binary (embedded tone JSON + models): do not hand-write; build via the UI (right-click slot > Load Folder > Cmd+Shift+G path > Open; save icon > name > Save; "+" = new empty chain, resets to mono).
- Two-amp "side by side" chains use the plugin's Stereo mode (double-circle button): Puscifer Clean (L Vibro-King, R JCM800), Puscifer Drive (L TS9>Vibro-King, R TS9>JCM800), Drab Majesty (L Princeton, R Peavey Classic 50).
- Model inside each block = first in the folder, except Disintegration Drive (SD-1 Drive-II, Zodiac CH1 IN1 standard rotary). The preset save has no folders (one flat list).

## Gear pictures in the presets (2026-12-04 22:20)
- Why there were no pictures: blocks loaded with Load Folder are stored as local files (`"local": true`), with no TONE3000 tone link, so the plugin has no picture. Blocks picked in the plugin's own tone browser keep the tone link, its pictures, and all models (streamed: the block shows e.g. 1/6).
- The browser search only appears when the plugin is logged in (Amir logged in himself).
- Rebuilt 39 of 40 presets through the browser, same order, same names. 30 of the 38 tones have a picture on TONE3000; the 8 without one stay local blocks (Peavey Ultra, Orange OR120, Naylor, Hiwatt Fane cab IR, Orange AD30, V30 4x12 IR, Turbo Rat, SVT-2 Pro). Placebo Crunch (Orange OR120 only) was left as it was.
- Disintegration Drive keeps its picks: SD-1 Drive-II, Zodiac CH1 IN1 standard rotary (model 18/24 in the online order). All other blocks start on model 1 of the online list.
- Stereo kept: Puscifer Clean, Puscifer Drive (TS9 in both rows), Drab Majesty.
- Checked: each preset's tone ids match candidates.html; the only gaps are the 8 no-picture tones, which are local blocks.
- Backup of the 40 presets before the change: `music-tools/tone-library/preset-backup-2026-12-04/` (copy back into ~/Library/Application Support/TONE3000/Presets to undo).
- Online blocks need the internet to fetch a model the first time it is used.

## Drive / distortion research (2026-12-04 late)
- Asked: research the drive chain of every artist in the library. Effects (chorus, delay, reverb) get built later as Ableton presets.
- Result: `music-tools/tone-library/drive-chains-2026-12-04.md`, per artist and era, each claim with a trust mark and source.
- Done from search summaries only; pages not opened. TONE3000 availability of the missing pedals not checked.
- Biggest gaps vs the presets: Mogwai (Big Muff / Fab Tone), Radiohead (ShredMaster), Cure early (Storm pedals, second-hand source), SP leads (Distortion+), bass fuzzes (FY-2, Big Cheese, RAT, GT2).

## Drive pedals added to presets (2026-12-04 22:36)
- Searched the plugin browser for the missing drive pedals from drive-chains-2026-12-04.md.
- Added (only where the pedal belongs to that preset's album/era):
  - Mogwai Drive: EHX Big Muff Pi (ethanmh, 25 models) before the JCM900 SL-X. Version is a guess, sources only say "Big Muff".
  - Smashing Pumpkins Fuzz: MXR Distortion + (MaestrodiMusica) first in chain, saved switched OFF (leads only).
  - Puscifer Drive: BOSS FZ-2 Hyper Fuzz (romainstdr, no picture) between TS9 and amp in both rows, saved switched OFF. FZ-2 as "the old Boss fuzz" is a hypothesis.
- Found but not added (no preset of that era, or weak capture): Marshall ShredMaster (Radiohead, other era than In Rainbows), Boss BD-2 (Cure SOLW preset is Clean), ProCo RAT (Pixies Head Carrier era), SansAmp GT2 (540 downloads, Tool preset already 4 slots), Big Cheese clone (42 downloads), Shin-ei FY-2 (55 downloads, a Spice model).
- Not on TONE3000: Danelectro Fab Tone.
- Not searched: Storm pedals, Roger Mayer Voodoo, ZVEX Octane.

## Emo / goth batch research (2026-12-05)
- Asked: research Sunny Day Real Estate, American Football, Brand New, Title Fight, Joy Division guitar, Interpol guitars, Cocteau Twins, The Sisters of Mercy, Soft Kill (Siouxsie removed by Amir).
- Result file: `tone-library/emo-goth-batch-2026-12-05.md` (chains, trust marks, TONE3000 tone ids, sources).
- TONE3000 has an API search: `GET /api/v1/tones/search?query=&page_size=` (same Bearer key).
- Ready (documented + gear exists): Hoerner (SDRE), Holmes (American Football LP1), Cocteau Twins preamps, Sumner (Vox UL730, simulated models), Hussey (JC stand-in, no JC-60).
- Thin: Title Fight (fan sources), Brand New (tour diagram only), Interpol amps unknown, Soft Kill amp unknown, Gary Marx used no amp.
- Not done: nothing downloaded, no presets built, candidates.html unchanged. Needs Amir's go.

## Drive-only search (2026-12-05)
- Asked: search only for drive, all artists (both batches). File: `tone-library/drive-search-2026-12-05.md` (tone ids per pedal, gaps, 8 buildable drive presets).
- 11 drives already in presets, about 35 found and unused, 18 not on TONE3000 (Storm, Voodoo, Fab Tone, Reuss, Experience, Octane 3, RE-501, ...).
- Also 12-05: theory sheet (`Music Theory Reference/index.html`) got "Standard · E A D G B E" in the second-guitar tuning list; not committed.
- Nothing downloaded, no preset changed. Building drive presets needs Amir's go.

## Drive presets built (2026-12-05 14:27)
10 new presets in the TONE3000 plugin (50 total), all blocks online (pictures), all on model 1, checked on disk with `strings`:
- The Cure - Songs of a Lost World - Drive: SD-1 82811 > BD-2 80476 > JC-120B 10912
- Radiohead - The Bends to OK Computer - Drive (ShredMaster): ShredMaster 78738 > Fender Eighty-Five 75367
- Deftones - Gore - Drive (Chino): Rivera Knucklehead Tre 2731 (no picture) > Orange PPC412 70608 (cab is a stand-in)
- Wild Nothing - Life of Pause - Drive: EQD Hoof 101045 > Roland RE-201 preamp 85267 (stand-in for RE-501; the RE-301 tone is a static IR, not usable for gain) > '65 Twin 89797
- Puscifer - 2022 rig - Drive: Fuzz Factory 68604 > OCD 102967 > Mesa Mark IIc+ 81803
- Bass - Pixies - Beneath the Eyrie - Drive (RAT): RAT 2 102945 > SansAmp BDDI 31010 > SVT-CL 8x10 109749
- Bass - Radiohead - Colin fuzz (Shin-ei): FY-2 116289 (simulated) > SansAmp 31010 > SVT 109749
- Bass - Tool - Justin Chancellor rig - Drive (GT2): Demeter 43845 > SansAmp GT2 37894 (no picture) > GK 2001RB 108467 > SVT cab 45241
- Placebo - Without You I'm Nothing - Fuzz (Big Muff): Green Russian 5121 > JCM900 SL-X 99813 (pedal source is gear lists only)
- Title Fight - Floral Green - Drive: Black Russian Big Muff 89708 > JCM800 2203 89825 (fan sources only)
Not checked by ear, no levels set, no model picked. UI note: default small plugin window; slots (436,295) (588,295) (740,295) (850,295); search box (610,221) needs cmd+a before typing; first result (460,298); save icon (628,151), name field (571,207), Save (571,236); new preset (650,151). The plugin was loaded on the Guitar group of his Untitled set and left there.

## Model + gate pass (2026-12-05 15:20)

Asked: pick the right model inside each block (drive and clean presets) and gate every drive preset at about -50 to -40 dB.
Backup before the pass: `tone-library/preset-backup-2026-12-05/` (all 50). Undo = copy back to the Presets folder.

Gate: -45 dB, on, in all 23 drive presets (read back from the preset files). Clean presets stay at the default -80.

Models changed (block: model, position):
- Title Fight Drive: Big Muff CLASSIC 2/4, JCM800 CRUNCH 3/6
- The Cure Lost World Drive: SD-1 Gain 4, 4/8
- Deftones Gore Drive (Chino): Rivera "06. Gain 1 NoBoost-HiGain" 6/40
- Wild Nothing Drive: RE-201 "Instrument level 10" 3/10
- Placebo Fuzz (Big Muff): FULLGAIN OPENTONE 5/5
- Bass Radiohead Colin fuzz: Companion F10 3/3
- Bass Tool GT2: "Sansamp GT2" 3/3
- Bass Tool original: Turbo Rat D50 F0, 8/13 (was D15 F0)
- Deftones Saturday Night Wrist Drive: JMP-1 "OD1 Gain 20" 2/3
- Mogwai Drive: Big Muff "T5 S7" 21/25
- Placebo Loud Like Love Drive: JCM800 HOT 4/6
- Placebo Crunch (Orange): OR120 "(Crunch)" 4/9
- Radiohead In Rainbows Drive: SD-1 "APP-SD1-Drive-III" 3/9
- Smashing Pumpkins Fuzz: Op-Amp Big Muff "V-6 T-5 S-10" 16/35
- The Stone Roses Drive: Fuzz Face "Vol 7 Fuzz 9 Bias 5" 8/11
- Puscifer Money Shot Drive: right-side JCM800 CRUNCH 3/6
- Deftones Gore Clean (Chino): KR7 "Deluxe Clean" 8/8
- Drab Majesty Clean: Peavey Classic 50 "(Clean) + SM57" 5/8 (was on Drive)
- Bass Joy Division: Hiwatt "HIWATT-100 Clean" 5/6
- The Cure Bass VI: Peavey Ultra "07. CH1 UnBoosted A-Clean" 7/70 (was CH3 HiGain)

Gate only, model 1 kept: Radiohead ShredMaster, Puscifer 2022, Bass Pixies RAT, A Perfect Circle Mer de Noms, Gilmour Lead, Placebo WYIN Drive, The Cure Disintegration Drive.
Other clean presets checked by model name, left on model 1.

Open:
- Bass Deftones x2: SansAmp PSA-1 tone 86870 holds only guitar Marshall-style models, no bass setting. Not changed.
- Model picks = my reading of the model names, not documented settings. Nothing checked by ear. Input/output levels not set.

## Research queue + big run (2026-12-11)
- Amir built a queue of 18 bands/players in `tone-library/research-queue.md`, then said "run".
- Results: `tone-library/queue-batch-2026-12-11.md` (rigs, trust marks, TONE3000 ids, summary of what a preset can be built from, sources). Search script (read-only): `tone-library/search_queue_gear.py`.
- Preset-ready with documented gear: DIIV, My Bloody Valentine, Sonic Youth (Ranaldo + Moore), Fontaines D.C. (Curley), Cocteau Twins HOLV era, Troy Van Leeuwen 2013, Opeth Damnation clean, Steven Wilson studio clean.
- Thin: Slowdive, Editors, Velvet Underground, The Horrors, Interpol, Beach Fossils. No amp found: Depeche Mode albums, The Soft Moon, Pale Blue Eyes, Warren Ellis.
- Bands close to Fontaines D.C. listed (names only), not in the queue.
- Nothing downloaded, no preset built.
- Last round 12-11: The Murder Capital, Just Mustard, shame, SPRINTS, Gurriers, Dry Cleaning (queue 19-24), results appended to `queue-batch-2026-12-11.md`. Preset-ready: The Murder Capital (Roper), Just Mustard (Kalyon), shame (both), Dry Cleaning. Script `search_round2_gear.py` (read-only).

## Midwest emo + American Football (2026-12-11)
- Amir asked for the 2026 "Midwest goth emo" sound. Search found the Midwest emo revival but no goth crossover scene; darkest link = American Football LP4 (2026). Amir: "Use American Football".
- Rigs (Premier Guitar Rig Rundown 2023, no LP4 gear list exists) + TONE3000 ids in `tone-library/midwest-goth-emo-2026-12-11.md`. Five preset ideas: Kinsella clean / push, Holmes clean / snarl, LP1 Holmes (Valvestate, trust B).
- Nothing downloaded, no preset built.

## Amir's references rig search (2026-12-14)
- Searched Ruby Haunt, Acid Ghost, SDRE "Pillars" (from positioning.md Influences). Results: `tone-library/amir-references-2026-12-14.md`.
- SDRE: already on file 12-05 (Hoerner Les Paul -> Marshall, no FX). Ruby Haunt + Acid Ghost: no gear documented anywhere. Nothing built.
- Also this stretch: theory page got Midwest emo (D A E A C# E) + Drop D tunings (not committed); soft piano MIDIs in `music-tools/compose/`.

## Duplicate preset cleanup (2026-12-15)
- Read the captures inside all 50 presets; 5 groups had the exact same chain. Amir picked the keepers: Mogwai ATLC Clean ('65 Twin) · The Cure Seventeen Seconds Clean (JC-120) · Bass The Stone Roses (SVT-CL) · Bass Radiohead Colin 2019 (SansAmp + SVT-CL) · Bass Deftones SNW (PSA-1).
- On his "Yes, move them": backup of all 50 in `tone-library/preset-backup-2026-12-15/`, then 9 moved to the Trash (not deleted): APC Eat the Elephant Clean, Gilmour On an Island Clean, Placebo WYIN Clean, Wild Nothing LoP Clean, Cure Songs of a Lost World Clean, Bass Interpol, Bass Placebo, Bass Pixies (plain; the RAT Drive stays), Bass Deftones era. 41 presets now.
- Not checked: Placebo Crunch (Orange), Deftones SNW Clean (Chino), Cure Bass VI (my scan read only their cab).
- Open: bass presets sort first ("Bass - ..."); the name is stored inside the file, so the fix is Save As in the plugin with the band first. Not done.
- Build plan: Hoerner, Slowdive, Opeth clean, Beach Fossils are near-copies of existing chains (no decision yet).
- TONE3000 v0.0.14 out 2026-12-15 (installed: 0.0.12). Not downloaded.

## Bass presets renamed, band first (2026-12-16)
- Done with the plugin's own rename (pencil in the preset list, inside Ableton), not by editing files. Same preset ids, file and internal name both changed, no leftovers. Still 41 presets.
- New names: "<Band> - <Album/rig> - Bass" (drives: "... - Bass Drive (RAT)" / "(GT2)"). 9 presets: APC, Deftones SNW, Joy Division, Pixies RAT, Radiohead 2019 + Shin-ei, Stone Roses, Tool rig + GT2. Cure Bass VI already band-first.

## All presets short names + bass batch last (2026-12-16)
- Amir: no "..." in the list, bass as one batch at the end. Done via the plugin rename pencil in Ableton (25 renames), checked on disk: 41 presets, same files.
- Rule for new presets: name max ~35 characters (list cuts longer names; a bigger plugin window does NOT help, the UI scales). Format "Band - Album/era - Clean/Drive/Fuzz".
- Bass presets start with "~ Bass - Band - ...": "~" sorts after every letter in the plugin list. File names drop "~" and "/", the name inside the file keeps them.
- Shortened: SNW = Saturday Night Wrist, WYIN = Without You I'm Nothing, Bends/OKC, Love Continues, Lost World, 1989 (Stone Roses), Faith era (Cure Bass VI stays with The Cure).

## TONE3000 v0.0.14 upgrades (2026-12-16)
- Plugin in Ableton = 0.0.14 (VST3/AU); the standalone app is still 0.0.12 (not used).
- Puscifer Money Shot Clean + Drive: rebuilt as a blend ("Vibro-King blended with a Marshall", Mitchell, AltWire 2016). Drive = TS9 > FZ-2 > split > Vibro-King | JCM800 > merge (one TS9 and one FZ-2 now, were two of each). Clean = Vibro-King | JCM800 > merge. Merge sums to mono, fits the mono Gtr/Insert track.
- How in the UI: click the wire between two blocks > Branch (blocks before are shared) or Merge (blocks after are shared). Click the dot again to remove.
- Normalise: already ON for every block by default (Settings > Per-Block Normalization only shows a per-block off switch). The update dropped the +-24 dB limit, so presets level-match with no change needed.
- Pedal gaps re-searched (search_gaps_recheck.py): none of the 18 missing pedals was uploaded since 12-05. All found ✅ pedals are already in presets.
- Careful in Ableton: Escape closes the plugin window; typing when the plugin search is not focused goes to Live (space = play).
