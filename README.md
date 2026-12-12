# Bolt Bird Crossword — Mini Edition

This repository combines the supplied AviList v2026 species export, the initial international candidate list, and two **draft-only** clue banks with a deterministic daily crossword builder.

## Important content status
- `birds/worldwide-species.json` is the supplied AviList-derived global species dataset.
- `clues/species-clue-drafts.json` contains 2,000 taxonomy/distribution draft prompts for 1,000 candidate species.
- `clues/birding-knowledge-drafts.json` contains 104 birding-knowledge draft prompts.
- The clue banks are **not approved for publication**. They retain `verified: false` and `editorial_status: draft`. Review each clue against an authoritative source before changing those fields.
- The generator deliberately refuses to use unverified or draft clues. This prevents draft content from silently becoming a live daily puzzle.

## Generate a daily puzzle
From this repository root, after editorial approval of at least six clue records:

```bash
python tools/generate_daily.py --date 2026-12-13
```

Optional arguments: `--size 9`, `--words 9`, `--out puzzles/daily/2026-12-13.json`.

The date determines the random seed, so rebuilding from the same approved clue bank and date is deterministic. Publish the resulting JSON as a fixed daily file; do not regenerate an already published date after the clue bank changes.

## Puzzle JSON
The output includes a compact playable grid, numbered Across/Down entries, clues, a solution grid, and `status: generated_review_required`. The solution is included for the game client/editor workflow; do not expose it in the player-facing page source if answer secrecy is required. A production build should strip `solution` from the public payload and keep it server-side or in a protected build artifact.

## Next integration step
The Blogger game page should fetch `/puzzles/daily/YYYY-MM-DD.json` from the published GitHub Pages/raw hosting location. The Blogger embed needs a client-side renderer and hint/scoring logic; this repository currently supplies the content pipeline and puzzle generator, not the finished Blogger interface.
