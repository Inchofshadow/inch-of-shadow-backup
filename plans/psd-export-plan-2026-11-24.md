# Plan A: "Save as PSD" on the RM Layout page (⚙️ System 91, 2026-11-24)

Amir 11-24: "Yes, plan A", after seeing the demo PSD (9 layers, opened in PhotoCraft 0.23.1).
Status: built and merged into main 2026-11-28 (0ec0b25); live after the next Release Manager restart. Lessons: plans/build-lessons.md.

## Goal
One button on the Layout page turns the cover exactly as RM shows it into a PSD with real, named layers,
so Amir can finish a cover by hand in PhotoCraft (or any PSD app). His keeps, picks and art files never change.

## What the PSD holds (bottom to top)
| Layer | Kind | From |
|---|---|---|
| Background (sky, moon's old place cleared) | pixels | painter, as today |
| Hill, New tree, Trees, Moon, Owl, Stars, Line | pixels, one each, in the keep's colours | painter, same maths as today |
| Effects (e.g. Xerox 25% not-moon, Anaglyph 57% trees) | pixels, one per effect, opacity + mask as on the page | painter's effect images |
| Moonlight, Rim light, Grain, Corners | pixels, one each, only when on | painter's finish stage |
| Title, Artist name | live text (editable) | the keep's font, size, place, colour |
| Title + name as pixels | pixels, hidden | painter's text with grain + shadow, a safety copy |
| Group "Picture" / "Text" | folders | |

Size: 3000 px (4000 as an option), same as the Export buttons. The picture layers are made from the 1024 px art and
enlarged the same way Export does today (no AI). Text is sharp at any size.

## How it works (3 parts)
1. **Painter (browser, `playground_layout.html`)**: one new function next to `render()` that paints each piece
   onto its own see-through canvas with the same maths the page already uses, plus the text settings as plain numbers.
2. **Button**: "⬇️ Save as PSD" in the existing Export row. It sends the pieces (PNG) + a small settings file to a new
   route `POST /playground/<slug>/layout/psd`.
3. **PhotoCraft connector (`release_manager/tools/photocraft.py`)**: the one shape from the research file:
   `run(input_dir, recipe) -> output_path`. It calls `photocraft-cli run --new ... --cmd file.placeEmbedded ... --cmd type.create ...`.
   - Fixed argument list, no shell, 120 s time limit, every path checked to sit inside the project.
   - Output: a new file `artwork/edits/<release>/photocraft/<slug>-keep<id>-<date>.psd` + a JSON note
     (tool, version, keep id, settings). Nothing is overwritten.
   - PhotoCraft missing = the button is greyed with "PhotoCraft not installed"; nothing else changes.

## Safety
- Upload checked: only PNG, known layer names, size cap; settings checked with the same rules as a keep (`_clean_layout`).
- Scratch pieces go to a temp folder, moved to the Trash after the PSD is written.
- No AI anywhere. No data leaves the Mac.

## Proof before "done"
1. Flatten the PSD with `photocraft-cli convert` and compare it with RM's own 3000 px export of the same keep:
   visible difference = 0 (number + side-by-side picture).
2. Open it in PhotoCraft: every layer named, text editable, each eye hides only its piece (screenshot).
3. Tests: connector builds the right command, refuses a path outside the project, reports a missing app and a
   timeout; route refuses bad uploads.
4. The keep #50 cover (Half the Night) as the test case.

## What Amir decides before the build
1. **Fonts**: ✅ done 11-24 (Amir: "Yes, install fonts"). Barlow Condensed ExtraBold + Pirata One copied from
   `docs/brand/fonts/free/` to `~/Library/Fonts` (none there before; undo = move those two files to the Trash).
   PhotoCraft sees both: use the PostScript names `BarlowCondensed-ExtraBold` and `PirataOne-Regular` in `type.create`.
2. **Canva check** (optional): upload one test PSD to his Canva to see if it opens with layers. That sends the file
   to Canva, so only on his yes.

## Not in Plan A
- B (promo frames from the PSD), C (LightCraft looks for shoot photos): later, own plans.
- No change to Keep, Export, picks or any existing file.

## Size
About one build session: painter function (largest part), route + connector, tests, proof.
