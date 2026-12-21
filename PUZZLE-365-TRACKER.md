# 365 × 3 Puzzle Production Tracker

Last updated: 2026-12-21 (after twenty-seventh Cornell glossary batch)

## Target

| Difficulty | Target puzzles | Default grid | Approved clues currently available | Clue target |
|---|---:|---:|---:|---:|
| Easy | 365 | 5 rows × 7 columns | 93 | 500 |
| Medium | 365 | 11 × 11 | 91 | 500 |
| Expert | 365 | 11 × 11 | 87 | 500 |
| **Total** | **1,095** | — | **271** | **1,500** |

Counts include the six approved Easy records in `approved-first-puzzle.json`
and the 30 approved records in `approved-medium-expert-clues.json`, plus two hundred thirty-five
source-checked records in the twenty-seven Cornell glossary batches. Draft
candidate records are not included.

## Puzzle inventory

The daily folder contains the historical Easy files for 12, 13 and 14 December
2026; 14 December is a temporary copy of 13 December and does not count as a
unique puzzle. It also contains the first generated set for 21 December 2026:
`2026-12-21.json` (Easy), `2026-12-21-medium.json` (Medium), and
`2026-12-21-expert.json` (Expert). These three files passed the repository's
structural validation workflow. They remain `generated_review_required` and
do not count as editorially complete.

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
  Bird Academy's A-to-Z glossary across twenty-five batches: seventy-nine Easy, seventy-eight
  Medium and seventy-eight Expert.
- New approved clue totals: Easy 93, Medium 91, Expert 87 (271 total).
- The generator loads approved clue-bank files matching `approved-*.json` by
  default, including all twenty-seven Cornell batches.
- The remaining gap is 407 Easy, 409 Medium and 413 Expert clues to reach
  500 in each category. The bank still needs substantial expansion before
  producing a full year of varied puzzles.
