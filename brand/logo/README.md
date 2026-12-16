# Ismailco logo (approved Dec 2026)

Vector redraw of the original logo. The original design file was not available; only the 180×75 px web logo exists (`company/profiles/assets/ismailco/logo-ismailco.png`, kept for reference).

Approved by the marketing manager, with one change from the first draft: the test tube (the "I") stands **in front of** the S, fully visible, as in the original logo. The S tail runs behind the tube.

| File | Use |
|---|---|
| `ismailco-logo.svg` / `ismailco-logo-3000.png` | Full color, white or light backgrounds |
| `ismailco-logo-white.svg` / `ismailco-logo-white-3000.png` | Red or dark backgrounds (PNG is transparent) |
| `ismailco-icon.svg` / `ismailco-icon-1200.png` | "IS" mark alone: social profile pictures, favicon |

Lettering: Questrial (SIL Open Font License, `assets/fonts/`), converted to outlines, so no font is needed to open the files.

Rebuild: `python3 scripts/logo/build_logo.py assets/fonts/Questrial-Regular.ttf brand/logo`, then export PNG with `node scripts/logo/svg2png.js IN.svg OUT.png WIDTH [background]`. The profiles use a copy at `company/profiles/assets/ismailco/logo-ismailco.svg`: copy it again after any change.
