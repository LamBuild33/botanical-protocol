# Parked items (removed from the protocol, kept as research notes)

An item is "parked" when it is taken out of the calculator, lists and cautions but kept as a research note.
Each parked item has:
- a **patch file** that holds exactly what was removed from `src/protocol.html`
- a **commit** marking the last commit where the item was fully in

## Put an item back
1. `git checkout new-additions` (or the branch you are working on)
2. `git apply -R --3way notes/parked/<item>-removal.patch`
   (reverse-applying the patch puts the removed code back; if lines have moved, `--3way` merges them)
3. `bash scripts/build.sh` (this rebuilds the baked page text)
4. Open the page, check the item's row, limits table, serving list, shopping list, steps, cautions
5. Remove or edit its "researched, not added" note card, and fix the Sources count if you add sources

Heads-up: the patches hold only the hand-written source lines (not the auto-built page text, which `build.sh` regenerates). A patch applies cleanly only if later edits did not touch the same lines. When they did, `--3way` leaves a few conflict markers (`<<<<<<<`) in `src/protocol.html`; keep both sides where they differ, then build. Tested on the current draft: the cranberry patch applies cleanly; the silver and charcoal patches leave a handful of conflicts (they overlap later edits to the intro line, short-term list and sources count).

If the patch will not apply, read the old version directly: `git show <commit>:src/protocol.html`

## Parked now
| Item | Why parked | Patch | Last commit where it was in |
|---|---|---|---|
| Colloidal silver | No human study shows a benefit; silver builds up (argyria) | silver-removal.patch | commit `3d3ad1f` |
| Activated charcoal | Not shown to stop "die-off"; binds medicines and nutrients; no benefit shown for detox | charcoal-removal.patch | commit `1642f22` |
| Cranberry juice | Evidence is for urinary tract and H. pylori, not the gut/parasite goal; kidney stone and warfarin cautions | cranberry-removal.patch | commit `2edaaf8` |

Sources keep their numbers when an item is parked (numbers are by position), so citations never shift.
