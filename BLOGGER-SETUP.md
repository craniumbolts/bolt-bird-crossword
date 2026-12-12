# Add Bolt Bird Crossword to Blogger

1. Publish this repository with GitHub Pages (or another static JSON host).
2. Make sure the daily puzzle JSON is available at:
   `https://YOURNAME.github.io/YOURREPO/puzzles/daily/YYYY-MM-DD.json`
3. Open `blogger-embed.html` and replace `RAW_BASE_URL` with the base URL, without a trailing slash.
4. In Blogger, open the page editor for the Cranium Bolts Games page.
5. Switch to HTML view and paste the complete contents of `blogger-embed.html` where the game should appear.
6. Save and preview on desktop and mobile.

## Important
- This embed expects the JSON shape produced by `tools/generate_daily.py`.
- The generator currently refuses draft/unverified clues. Editorially approve clues before generating a puzzle.
- This is a client-side casual puzzle. Answers delivered to a browser can be inspected by a technically curious visitor; it is not cheat-proof.
- The game currently implements the board, clue selection, keyboard/touch input, timer, reveal-letter, reveal-word, check, local streak, and share result. It does not yet include server-side leaderboards or anti-cheat scoring.
