# 365 × 3 Puzzle Production Tracker

Last updated: 2026-12-21 (after eligibility audit of approved clue files)

## Target

**Eligibility audit (21 December 2026):** Across the 34 Cornell batches and two base approved banks, 227 records currently pass the generator's approval, source-link, difficulty, and 3–11-letter filters. There are 205 distinct normalized answers across those records (22 duplicate records). These are raw eligible/unique totals across all levels, not yet reconciled into unique per-difficulty tracker counts. The headline per-difficulty figures below are therefore provisional and should not be used as audited totals.

| Difficulty | Target puzzles | Default grid | Approved clues currently available | Clue target |
|---|---:|---:|---:|---:|
| Easy | 365 | 5 rows × 7 columns | 101 | 500 |
| Medium | 365 | 11 × 11 | 99 | 500 |
| Expert | 365 | 11 × 11 | 95 | 500 |
| **Total** | **1,095** | — | **295** | **1,500** |

Counts include the six approved Easy records in `approved-first-puzzle.json`
and the 30 approved records in `approved-medium-expert-clues.json`, plus two hundred fifty-three
source-checked records in the twenty-nine Cornell glossary batches. Draft
candidate records are not included.

## Puzzle inventory

The daily folder contains the historical Easy files for 12, 13 and 14 December
2026; 14 December is a temporary copy of 13 December and does not count as a
unique puzzle. It also contains generated sets for 21 and 22 December 2026. The 21 December
files are `2026-12-21.json` (Easy), `2026-12-21-medium.json` (Medium), and
`2026-12-21-expert.json` (Expert). The 22 December files are
`2026-12-22.json` (Easy), `2026-12-22-medium.json` (Medium), and
`2026-12-22-expert.json` (Expert). Both sets passed structural validation. The 22 December set has also had
its clue answers and wording checked against the cited source pages; each entry
is marked `source_checked`. This is source-level editorial review, not
independent ornithological peer review. The 21 December set remains
`generated_review_required`.

## Generator work completed

- Generator now requires an explicit `--difficulty`.
- Default dimensions are Easy 5×7, Medium 11×11 and Expert 11×11.
- Only clues marked both `verified: true` and `editorial_status: approved`
  with a matching difficulty are eligible.
- Approved Easy and approved Medium/Expert clue banks are included by default;
  draft banks are also read but remain ineligible until approved.
- Output filenames are separated by difficulty, and existing files are never
  overwritten.
- Grid output preserves the requested full dimensions.
- Generated files remain `generated_review_required`; generation is not
  editorial approval.
- Added `tools/validate_puzzle.py` for structural checks of dimensions,
  answer placement, clue numbering, cell/solution consistency, letter
  coverage and connected crossings.

## Completion rules

A puzzle counts toward the 1,095 target only after:
1. It is generated at the correct difficulty and dimensions.
2. Structural validation passes.
3. Every clue and answer is checked against its recorded source.
4. Editorial review is complete and its status is explicitly updated.

## Immediate content gap

There are not yet enough approved clues to produce a full year of distinct,
well-varied puzzles. The clue banks must grow towards 500 approved clues per
difficulty. Reusing the same small set of answers across hundreds of dates is
not an acceptable substitute.


## Latest validation

- GitHub Actions run `50739683668` completed successfully.
- The workflow generated and validated one test puzzle per difficulty and then
  validated the three committed 21 December puzzle files against their expected
  difficulty and dimensions.
- First generated set: Easy 6 entries; Medium 6; Expert 7.
- Structural validation is not source-level editorial review. None of these
  three new files is marked editorially reviewed.


## Clue-bank expansion

- Added two hundred eight reviewed glossary clues from Cornell Lab of Ornithology
  Bird Academy's A-to-Z glossary across thirty-one batches: eighty-seven Easy, eighty-six
  Medium and eighty-six Expert.
- New approved clue totals: Easy 101, Medium 99, Expert 95 (295 total).
- The generator loads approved clue-bank files matching `approved-*.json` by
  default, including all thirty-one Cornell batches.
- The remaining gap is 399 Easy, 401 Medium and 405 Expert clues to reach
  500 in each category. The bank still needs substantial expansion before
  producing a full year of varied puzzles.


## Daily generation automation

- Added `.github/workflows/generate-daily-puzzles.yml`.
- The workflow generates Easy, Medium and Expert files for one date, validates
  all three, refuses to overwrite existing files, and commits the set only
  after all validations pass.
- The first automated run, GitHub Actions run `50749503502`, completed
  successfully for 22 December 2026. All three puzzle files were committed.
- The workflow is scheduled daily at 06:00 India time. Scheduled runs use the
  current India calendar date; manual runs accept an optional date.
- Generation and structural validation do not replace source-level clue checks
  or editorial approval.


## 22 December editorial review

- Reviewed all 20 clue entries across the Easy, Medium and Expert puzzles
  against the cited Cornell Lab, U.S. Fish and Wildlife Service, and Illinois
  Department of Natural Resources source pages.
- Updated the OWL clue to cite the current Illinois DNR raptor resource.
- Marked the 22 December entries and puzzle metadata as `source_checked`.
- Added the 22 December files to the puzzle-checks workflow so CI validates
  their dimensions and structure on future puzzle-file changes.
- Source checking is not a substitute for specialist peer review or playtesting.


## 22 December puzzle playtest pass

- Checked the stored answer placements against the solution grids for Easy,
  Medium and Expert; crossings are consistent with the stored solutions.
- Identified the related Medium answers FLEDGLING and FLEDGING as a possible
  player-confusion point. Sharpened the clues to distinguish the young bird
  from the process of leaving the nest.
- Structural CI passed after the 22 December files were added to validation.
- This is a focused editorial/playability pass, not a full human playtest
  with independent solvers.


## Cornell glossary clue bank — Batch 032

Added nine source-linked entries from the Cornell Lab Bird Academy glossary:
- Easy: AXIS, BACK, BILL
- Medium: BARBICELS, BARBULES, CARINATES
- Expert: CEREBELLUM, CHALAZAE, CORACOIDS

All entries are tagged verified and approved against the cited glossary page.


## Cornell glossary clue bank — Batch 033

Added nine glossary-linked clue records:
- Easy: AFTERFEATHER, BIPEDAL, CARRION
- Medium: CARPALS, COVERTS, FURCULA
- Expert: GEOPHAGY, PECTEN, PREMAXILLA

Each record includes the Cornell glossary source URL and approved-bank metadata.


## Cornell glossary clue bank — Batch 034

Added nine entries checked against the Cornell Lab glossary page:
- Easy: ABIOTIC, ALBUMEN, ARBOREAL
- Medium: ALLOPREENING, BROODPATCH, CREPUSCULAR
- Expert: AERODYNAMIC, ALLOPATRIC, ALLOMETRIC

The original batch included ALLOPREENING, which exceeds the 11-letter generator limit. It has been replaced with ALTRICIAL. All nine current answers fit the generator's 3–11 letter limit.


## Random daily puzzle bank

- Added `tools/manage_puzzle_bank.py` to build reusable Easy, Medium and Expert puzzle pools from approved clue records.
- The daily workflow now keeps at least 30 unused puzzles available per difficulty, randomly selects one unused puzzle at each level, and records its `bank_id` in the dated daily file.
- Selected puzzles are not reused while their bank IDs remain recorded in the daily archive. The pool is replenished when the unused count falls below 30.
- Every selected daily puzzle is structurally validated before the workflow commits it.
- Bank generation and random selection are automated in GitHub Actions; the revised workflow has been committed but still needs its first successful run to verify the end-to-end process.
- Bank puzzles and daily selections remain `generated_review_required` until source-level editorial review is completed.


## Clue-bank eligibility corrections — 21 December 2026

- Replaced the overlength answers ALLOPREENING (Batch 034) and AFTERFEATHER (Batch 033) with ALTRICIAL and ALIMENTARY. The latter wording should receive a further exact-headword/source check before the record is treated as editorially final.
- Moved ELECTROLYTES (Batch 010) and HERITABILITY (Batch 013) out of the approved pool because their normalized answers exceed the generator's 11-letter maximum.
- The headline clue totals above predate a full repository-wide eligibility and duplicate-answer audit. Treat those totals as provisional until that audit is completed; the generator independently filters ineligible records and duplicate normalized answers.
- Hardened random daily selection so it checks all three target dates and all three available pools before writing any daily files. A failed preflight will no longer leave a partial set of dated files.


### Random puzzle-bank CI smoke test — 21 December 2026
- The puzzle-check workflow now exercises `manage_puzzle_bank.py fill --count 1`, selects one unused puzzle for each difficulty into a temporary future date, and validates all three outputs.
- Run `50765045392` completed successfully. All steps passed, including the bank fill/selection smoke test and validation of Easy, Medium, and Expert.
- This confirms the one-puzzle-per-level path works in a clean CI workspace. It does **not** yet prove that the production target of 30 unused puzzles per difficulty can be generated, nor does it replace source/editorial review of bank puzzles.

### Two-day random puzzle-bank CI test — 21 December 2026
- Strengthened the smoke test to build two bank puzzles per difficulty, select puzzles for two consecutive future dates, and validate all six daily outputs.
- Added an explicit check that each difficulty receives a different `bank_id` on the two dates, preventing immediate reuse.
- GitHub Actions run `50765290585` completed successfully on commit `ab8083dd4af1e4a9a5f00675a09a356afa63b989`. The compile, per-difficulty generation, and random bank fill/selection steps all passed.
- This verifies the two-day no-immediate-reuse path with two available puzzles per level. It does **not** prove that the production pool can maintain 30 unused puzzles per difficulty, and it does not constitute editorial review or independent solver playtesting.
