# First trial: LightCraft + PhotoCraft on real files (⚙️ System 91, 2026-11-23)

Copies only, in the scratchpad; originals on Intenso and in Releases untouched. No AI feature used, no model downloaded. Test files moved to the Trash at the end (`~/.Trash/craft-trial-2026-11-23`).

## LightCraft 0.21.1: rebuild the photographer's Lightroom edit from the raw
- Photo: out-001 (`Outdoor Shoot 21/Raw/DSC_6181.NEF`), her settings `plans/control-panel/shoot-xmp/out-001.xmp` (no masks, no AI tools in it).
- Launched with its own settings folder and a scratch library (`LIGHTCRAFT_CONFIG_DIR`, `--library`, `--no-demo`), driven over its local control port (127.0.0.1 only).
- Import as a sidecar: the file was found (`sidecars: 1`) but no develop setting was applied (all at 0).
- Import as a preset (`preset.import`): mapped all but 4 fields (`CameraProfile` "Adobe Standard" -> LightCraft's own "Adobe Color"; AutoTone digests; ColorVariance). Light came across exactly (exposure -0.75, highlights -79, shadows +71, whites +18, blacks -14, contrast +5, vibrance +15, clarity/dehaze +3).
- White balance did NOT come across with the preset (stayed As Shot 4802 K); set by hand to her 5150 K / +5.
- Result: light and colour close to her JPG by eye. Crop WRONG: her rotated crop (13.95°) came out as an 811x2000 strip, off-centre, instead of her 2:3 frame.
- On launch it checks GitHub for updates (log: `craft_update::updater`), so it is not fully offline. Not tracking.
- Verdict: usable to grade our own photos with one look; not yet a faithful reader of her Lightroom edits (sidecar ignored, WB and rotated crop lost).

## PhotoCraft 0.23.1: layers + PSD from the command line
- File: a copy of the final Half the Night cover (3000x3000 JPG).
- `photocraft-cli run` added a Curves adjustment layer (soft S), a Hue/Saturation layer (-20) and a type layer, saved PSD (35 MB) in 0.6 s.
- `photocraft-cli info` reads back 4 layers (Background, 2 adjustments, type, still editable); `convert` to PNG renders as expected.
- Not checked: whether Canva or Photoshop opens this PSD (open issue #9020 says Photoshop can't open some PhotoCraft PSDs).
- Verdict: works for scripted layered drafts (promo frames, size variants) on this Mac, no clicks needed.
