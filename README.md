# Lightline

A 3D neon light-cycle arena game that runs in the browser.

**Play:** https://vapiagro-a11y.github.io/lightline/

- Solo against bots, 2 players on one keyboard, or **online with friends** (one player hosts and shares a 4-letter room code or invite link).
- Kill points, respawns, shunts, brakes, jumps, booster pads, mystery-box power-ups, three maps, six camera angles, synthesized sound and music.

Online play connects browsers directly (WebRTC via PeerJS); the free public PeerJS broker only introduces players to each other.

## Project files

- `index.html`, `sw.js`, `manifest.webmanifest`, `icon-*.png`: the live website (GitHub Pages serves this folder).
- `source/lightline.html`: the game source (one self-contained page).
- `source/build-site.sh`: run `sh source/build-site.sh` to rebuild `index.html` and `sw.js` from the source.
- `source/make-icons.py`: draws the app icons (`py source/make-icons.py`).
- `source/sw.template.js`: the service worker template (offline start and auto-update).
