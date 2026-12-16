# Ismailco logo

The only original we have is the 180×75 px web logo (`company/profiles/assets/ismailco/`). The original design file was not available, so the logo was redrawn as a vector.

## draft-v1 (Dec 2026): waiting for approval
- `ismailco-logo.svg`: full color, for white backgrounds
- `ismailco-logo-white.svg`: all white, for red or dark backgrounds
- `ismailco-icon.svg`: the "IS" mark alone, for profile pictures and favicons
- PNG exports: `ismailco-logo-3000.png`, `ismailco-logo-white-3000.png` (transparent), `ismailco-icon-1200.png`
- `logo-review-sheet.png`: the current logo next to the redraw

Lettering: Questrial (SIL Open Font License, `assets/fonts/`), converted to outlines, so no font is needed to open the files. The original typeface is unknown; Questrial is the closest free match.

Rebuild: `python3 scripts/logo/build_logo.py assets/fonts/Questrial-Regular.ttf brand/logo/draft-v1`. To export PNG: `node scripts/logo/svg2png.js IN.svg OUT.png WIDTH [background]`

Do not use it in public material until it is approved. Once approved, it replaces the upscaled logo in the profiles.
