# Build lessons (🛠 BUILD side chats)

Lessons from finished BUILD side chats, saved before the chat is deleted (rule: side-chat lessons before delete).
Read this file before writing a BUILD brief.

## ⚙️ System 91, Save as PSD (built 11-24, merged 11-28 as 0ec0b25)

What went wrong:
- Wrong files in his artwork folder: the first proof loaded keep #50 through `layoutSnap.start()`, which clears the keep's effects. A wrong PSD and export were written before "☆ Keep" (not "★ Kept") was noticed. Both went to the Trash.
- The live text position was reported as proven, but the grain layer covers it in the flattened picture. Only the Fable gate measured it.
- Options shipped without an end-to-end run (4000 px, whole-picture effects, rim light, grain, corners) until the gate ran them.
- Three refusal tests passed for the wrong reason: they asserted a refusal, not why.
- Old vs new RM in two tabs at once gave a false difference; three runs to isolate it.
- The commit message overstated the test count; amended before the merge.
- The wrong `launch.json` was edited first; both were restored.
- Long silences: the app had to nudge for updates.
- Plan side: the build started before the plan's Fable gate (Amir's call). The plan contradicted itself (pixel text hidden AND flattened PSD equal to the page), and it put Grain and Corners under the text while the page draws them over it. The proof covered keep #50 only, about half the branches.

Lessons:
1. Loading a keep for a proof: click its thumbnail and check "★ Kept" before making any file.
2. Proof coverage: every option a feature ships gets one real run; add a second made-up state beside the keep.
3. Old vs new comparisons: one after another, never two RMs at once; compare without text at 3000 px (text is not byte-stable between tabs).
4. Refusal tests: assert the reason; each case is complete except for one fault.
5. Worktree builds: a branch RM still writes into the real project folders, and tests that need ignored data files fail there. Say so in the brief; run the full suite after the merge.
6. A plan that carries its own proof rule goes through the gate before the build; that is where contradictions show.
7. Name the app right in tickets: PhotoCraft, not Photoshop.

Left open (noted on the ticket, not ticketed):
- `layoutSnap.start()` clears a keep's effects.
- Two RMs calling the effect route at the same moment once gave a different picture.
- Not run end to end: mirrored layout, a release on its own base picture, a centred or right-aligned title with letter spacing.
- A font picked from the Studio drawer gets PhotoCraft's default face in the live text.
- Each save puts about 100-150 MB of PNG pieces in the Trash.
