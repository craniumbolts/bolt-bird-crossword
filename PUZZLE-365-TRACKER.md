# 365 × 3 Puzzle Production Tracker

Last updated: 2026-12-21

## Target

| Difficulty | Target puzzles | Default grid | Approved clues currently available | Clue target |
|---|---:|---:|---:|---:|
| Easy | 365 | 5 rows × 7 columns | 14 | 500 |
| Medium | 365 | 11 × 11 | 13 | 500 |
| Expert | 365 | 11 × 11 | 9 | 500 |
| **Total** | **1,095** | — | **36** | **1,500** |

Counts include the six approved Easy records in `approved-first-puzzle.json`
and the 30 approved records in `approved-medium-expert-clues.json`. Draft
candidate records are not included.

## Puzzle inventory

The daily folder currently contains three dated files: 12, 13 and 14 December
2026. The 14 December file is explicitly a temporary copy of the 13 December
puzzle for interaction testing; it is not a distinct newly authored puzzle.
No Medium or Expert daily files are currently present.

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
