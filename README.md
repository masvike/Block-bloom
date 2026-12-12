# Block Bloom

A block puzzle game for the browser and phone home screen: drag pieces onto the board, fill whole rows or columns to clear them.

- While dragging, rows and columns that would clear turn the colour of the piece and bounce in a wave
- Three board sizes: Classic 8×8, Big 10×10, Giant 12×12
- Scoring (following the published Block Blast breakdown): 10 points for every block in each cleared line (80 for one 8×8 line); +200 bonus for 5 lines in one move, +300 for 6 or more; clearing the whole board adds 360 (8×8; 560 on 10×10, 810 on 12×12); line points are multiplied by the streak; placing a piece scores nothing
- Scenes: every full board clear moves on to a new scene (Night village, Sunrise, Spring meadow, Winter night, Northern lights) with new sky, hills and its own block colour family (candy, warm sunrise, greens, icy blues, neon violet)
- Streak: each move that clears a line raises the multiplier; it ends after 3 pieces in a row clear nothing
- Puzzle starts: about 1 new game in 3 begins with blocks already on the board; place the 3 pieces so the first two clear nothing and the last one (a 3×3 square or big corner) completes 3 rows and 3 columns at once, emptying the board
- Smart dealer: every new set of 3 pieces is checked by simulation before it is dealt. All 3 can always be placed in some order; on a crowded board the set can clear at least one line; when the whole board can be cleared with 3 pieces, that chance is offered about 3 times out of 4
- Sounds made in the browser (no audio files): a tap when placing, bells that rise with the streak, a tune for a full board clear; a speaker button turns them off
- Undo: one free undo per game, then each undo costs 15 flowers; it takes back everything the move earned
- Flowers and daily goals: 1 flower per cleared line, 10 per board clear, 20 per daily goal (3 new goals each day, 20 more for all three), a gift for each day you play in a row
- Village: spend flowers to light windows, plant a garden, put up lanterns and more in the background scene (10 items)
- Stats: games, lines, board clears, puzzles solved, best streak, best move and more
- Games are saved: each board size keeps its game in progress when the app is closed
- Works offline once installed

## Install on a phone

The game runs from GitHub Pages at `https://masvike.github.io/block-bloom/`.

- **iPhone:** open the address in Safari → Share → Add to Home Screen
- **Android:** open it in Chrome → ⋮ menu → Install app

## Files

| File | What it is |
|---|---|
| `index.html` | The whole game (HTML, CSS and JavaScript in one file) |
| `manifest.webmanifest` | App name, colours and icons for "Add to Home Screen" |
| `sw.js` | Service worker that caches the game for offline play |
| `icon-*.png` | App icons |
| `tools/build.py` | Adds the web-app tags to a plain game page |

When you change `index.html`, also bump `VERSION` in `sw.js` so installed copies pick up the update.
