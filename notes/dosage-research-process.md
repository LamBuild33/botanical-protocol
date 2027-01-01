# Dosage research process

Written 2026-12-31, after the item-by-item round was finished (the 14 drink items, then berberine, cranberry,
oregano oil, propolis, papaya seeds, pomegranate peel, *S. boulardii* and pumpkin seeds). **Use this for any new item, or
when an amount is questioned.** The user set the rules in section 1. Add updates at the bottom; don't rewrite.

Still in force and not repeated here: the rules in `notes/research-handoff.md` (report first, edit only after approval;
one item at a time; plain language; version 1 is frozen; rules 15, 16 and 17).

## 1. Rules for choosing an amount (from the user)

1. **Match the form.** A powder's amount comes from studies of the plain powder. An extract study stays on the research
   card, but does not set the amount or the "What you might feel" row. Exception: items that are extracts here.
2. **Match the reader.** Prefer healthy adults, or people whose illness doesn't cause the same symptoms. Stomach figures
   from people with ulcers or Crohn's disease don't go in the stomach row.
3. **The study must be about that item alone.** Dismiss a mixture, or a result that doesn't name the item.
4. **Use the real dose from the best-fitting trial**, and say how many people had side effects, out of how many.
5. **Start low, then build up if the stomach is fine with it**, towards the trial dose or the official ceiling. No
   waiting period unless a study supports one.
6. **How long a study ran is not how long someone can take it.** Never use a trial's length as a time limit. If no limit
   exists, write "No set limit found" and say how long the longest trial ran.
7. **Keep trial amounts separate from weight-based safety limits.**
8. **Once a day.** If the trial split the dose, say so. Don't suggest evening steps.
9. **Each row is about that item only.** Combined effects are a separate question.

## 2. Steps for one item

1. **Read what the page says now**: amount, calculator, limits table, time limit, stomach row, cautions, allergies, routine
   steps, shopping list, serving list, research card, source entries. Search the page; don't rely on notes.
2. **Check that each source on the page supports its own sentence.** This found most of the errors (section 4).
3. **Search for, separately:** plain-form trials with a dose; official guidance (European Medicines Agency, World Health
   Organization, Germany, Health Canada, a product label); side effects with numbers; cautions (pregnancy, allergy,
   medicines, illness); case reports of harm.
4. **Open the primary source** before saying what it does or doesn't say. Record: form, dose, once or split, how long, who,
   how many, side effects in each group, how many quit and why, who paid. Abstract only? Say so.
5. **If it's behind a paywall, give the user the link.** They have a .edu email and can often attach the PDF. Say whether
   the change depends on it.
6. **Report before editing:** one or two lines on the answer, a small table, suggested changes numbered, and one yes/no
   question at the end. Say what was not found. Correct earlier mistakes plainly.
7. **After approval, edit** (section 3). Report what changed, including anything that differs from what was approved.
8. **Ask about publishing separately.** "Change" or "add" is approval to edit, not to publish.

## 3. Edit and publish

**Edit**
- Run `verify.sh`, then `gate.py snapshot`.
- Edit only `src/protocol-v2.html`, and never inside a `<!--pre:...-->` block. Most amounts sit in two places: the
  static HTML, and the script after `const ITEMS`. Use a script that stops unless each old phrase is found exactly once.
- Add sources at the end of the list, update the count, and add one line per source to `notes/source-ledger.tsv`.
- Run `build.sh`, `gate.py check <zones>`, open the built page and check the item's rows, then `verify.sh && git commit`.
- Record it in `research-handoff.md`. An absence claim needs `[checked: date]` on the same line.

**Publish, only on a clear yes**
- Read both branch tips with `git ls-remote`. Merge `new-additions` into `main` without fast-forward, and restore
  `index.html` and `large-text.html` from `main`.
- Check version 1 against `9cb3119`, and that `v2/` matches the branch. Run `verify.sh`, commit, push, run
  `check-live-pages.sh`.
- Rebuild on `new-additions`. Wait for the Pages deploy, then open the live page and find the new wording.
- Update both private artifacts from `build/v2/tabs.html` and `build/v2/large.html`, after confirming their current
  versions. Record the merge and the new versions in `research-handoff.md`.

## 4. Mistakes this round caught, so look for these first

| What went wrong | Example |
|---|---|
| An extract's figure shown as if it were the plain item | Pumpkin seeds "4%"; pomegranate peel amount and time limit |
| A trial's length used as a time limit | *S. boulardii* "Up to 3 months"; pomegranate peel 8 weeks |
| A word like "uncommon" with no number behind it | *S. boulardii* wind and bloating |
| A source that doesn't contain the claim | Pumpkin seed "bloating"; symptoms from bitter seeds |
| One item's figure pasted into another item's row | A pumpkin seed figure in the propolis row |
| A news report or search extract used in place of the paper | *S. boulardii* one-year trial |
| A group of people described too broadly | Pomegranate trial: 45 ate the peel, not all 90 |

## 5. Next: the lead round (to be done in a new chat)

**Question:** how much lead could each ground item add per day at the page's amounts, and what is the total?

**Amounts on the page, 2026-12-31** (recheck before using): turmeric 1 tsp; black pepper 1/8 tsp; ginger 1/2 tsp; clove
1/4 tsp; Ceylon cinnamon 1/2 tsp; sage 1/8 tsp; thyme 1/4 tsp; fennel 1/4 tsp; papaya seeds 4 g; pomegranate peel 3.5 g;
pumpkin seeds 10 g. Where the page allows more, work out that amount too.

**Method, the same for every item**
1. Find tested lead levels for that item alone. Record the average, the highest, number of samples, country and year.
2. Lead per day (micrograms) = grams per day x lead level (mg per kg). Show a typical jar and a bad jar.
3. Record the grams-per-teaspoon figure used and where it came from.
4. Add up the items, and compare with the levels recorded in `research-handoff.md`: the FDA's 8.8 micrograms a day for women
   who could become pregnant, and California's 0.5. **Open both primary sources first**, and check what each level means
   and who it is for.
5. No test data? Write "unknown". Don't borrow another item's figure, and say the total leaves it out.
6. Report one table, biggest contributor first, before suggesting any change.

**Already found:** thyme averages of 0.40, 0.79 and 1.11 mg per kg (see "Lead round" in `research-handoff.md`).
Page sources on lead: 219 to 222, 302, 303, 304. The Lancaster study was dismissed for thyme, because it has no thyme result.
Look at it again only for items it names separately.

**After that:** combined stomach effects. Parked by the user: a column for the highest daily amount that official guidance
covers; the fennel menopause trial (Ghaffari 2020). Same rule 6 question still open: cranberry "Up to 8 weeks" and part of
turmeric's time limit also lean on trial length.

## Updates

- **2026-12-31:** the open rule 6 question at the end of section 5 is closed. Cranberry's 8 weeks is gone (no set limit found).
  Turmeric keeps 3 months, because the US health institute gives it as safety advice, not because of a trial's length.
  **Lesson: check whether an official body gives the time as advice before removing it.**
- **Also check the Cautions tab for each item.** Cranberry had no entry there, and its warfarin wording was weaker than
  Europe's guidance.
- **2026-12-31:** start the lead round from `notes/lead-round-brief.md`. It replaces the brief in section 5.

## 6. Starting a new chat

- **Point the new chat at one short brief for its one task**, such as `lead-round-brief.md`. Don't have it read all of
  `research-handoff.md`. This worked on 2026-12-31: a chat given the full history was paused by the app's biology safeguards, and
  one given the short brief ran. The cause was never confirmed.
- **Say plainly what the task is** ("a food-safety question: how much lead...").
- **The brief holds:** the user's rules, the current amounts in grams, the steps, what was already found, and where to look after
  approval.
- If a chat is paused anyway, use the option the app offers on that message.
- **Two chats can be open at once.** Run `git fetch` and read the tips with `git ls-remote` before every edit and push. If the
  branch has moved, pull the other chat's work in first. Never force-push.
