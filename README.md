# Block Bloom

A block puzzle game for the browser and phone home screen: drag pieces onto the board, fill whole rows or columns to clear them.

- Three board sizes: Classic 8×8, Big 10×10, Giant 12×12
- Scoring: +1 per block placed; line clears give `lines × 10 × lines`, multiplied by the streak; clearing the whole board gives a bonus of `N × N × 5`
- Scenes: every full board clear moves on to a new scene (Night village, Sunrise, Spring meadow, Winter night, Northern lights) with new sky, hills and its own block colour family (candy, warm sunrise, greens, icy blues, neon violet)
- Streak: each move that clears a line raises the multiplier; it ends after 3 pieces in a row clear nothing
- Smart dealer: every new set of 3 pieces is checked by simulation before it is dealt. All 3 can always be placed in some order; on a crowded board the set can clear at least one line; when the whole board can be cleared with 3 pieces, that chance is offered about 3 times out of 4
- Sounds made in the browser (no audio files): a tap when placing, bells that rise with the streak, a tune for a full board clear; a speaker button turns them off
- Vibration, always on and independent of sound: Android vibrates; iPhone (iOS 18+) gets a light haptic tap on the finger lift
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
