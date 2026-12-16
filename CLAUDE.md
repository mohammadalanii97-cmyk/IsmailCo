# IsmailCo — Working Rules for Claude

This repository is the home for all IsmailCo work: video production, business automations, and supporting assets.

## Who we are
- **Ismailco Medical (Jordan)** — the Jordanian branch of **Ismailiya Medical Company** (Iraq, est. 1979).
- We are **laboratory equipment specialists in Jordan**: agents for bioMérieux (main focus), Agena Bioscience and MMQC. (The Thermo Fisher agency has ended, as noted Dec 2026: do not list it as a partner.)
- Customers: MOH hospitals and central labs, military hospitals, private lab chains (Biolab, Medlabs, Mega Lab), private hospital labs.
- Videos target lab professionals and decision makers, not the general public (unless told otherwise).
- Full details: `company/ISMAILCO_JORDAN.md` (our company) and `company/ISMAILIYA_GROUP.md` (parent group).
- Company facts and numbers come from an older profile — confirm before putting them in a public video.

## Current focus
- **bioMérieux only for now:** VITEK 2 COMPACT (15/30/60), VITEK COMPACT PRO, VITEK MS PRIME, BACT/ALERT 3D (120/240/480 = 2×240) and BACT/ALERT VIRTUO, VIDAS and mini VIDAS.
- Each video explains the device **and** its kits/consumables; all kits for these devices are in scope.
- **Do not** make BIOFIRE content.
- Product knowledge base: `products/biomerieux/` (facts marked ✅ come from official bioMérieux pages/brochures in `products/biomerieux/docs/`). Use only ✅ facts in public videos; confirm the rest with the team.
- Ismailco is bioMérieux's exclusive distributor in Jordan since 2008 (company site: https://ismailcomedical.com).

## How we work
- **After every step, end the reply with what is still missing** (files, facts, links) from `NEEDED.md`, most important first, and keep `NEEDED.md` up to date.
- New files from the user arrive in `inbox/`; sort them into the right folders and tick them off in `NEEDED.md`.
- Read this file at the start of every session. It is the source of truth for rules and style.
- Before making a video, review `brand/` and the relevant material in `references/`.
- Each video gets its own folder under `videos/` (copy `videos/_template/`). Name folders `YYYY-MM-DD-short-slug`.
- Keep raw reference material in `references/`; never overwrite or delete it.
- Large media files (video renders, raw footage) should not be committed unless agreed — keep final exports small or link to them.

## Repository layout
| Folder | Purpose |
|---|---|
| `company/` | Company knowledge: parent group, Ismailco Jordan, source documents |
| `products/` | Product knowledge per brand (devices, kits, selling points, video angles) |
| `brand/` | Brand identity: voice, colors, fonts, logo usage |
| `references/images/` | Reference pictures (style, mood, layout) |
| `references/videos/` | Example videos / links to videos we want to resemble |
| `references/notes/` | Notes on what we like in each reference |
| `videos/` | One folder per video project (script, shot list, assets, exports) |
| `automations/` | Business automation scripts and workflows |
| `scripts/` | Helper tools (rendering, file conversion, etc.) |
| `assets/` | Shared music, sound effects, fonts, logos |

## Video rules
_To be filled in once references are reviewed._
- Format / aspect ratio: TBD (e.g. 9:16 for Reels/TikTok/Shorts, 16:9 for YouTube)
- Length: TBD
- Language(s): TBD
- Hook: the first 1–3 seconds must grab attention
- Captions / on-screen text style: TBD
- Music & pacing: TBD
- Call to action / ending: TBD

## Automation rules
_To be filled in as automations are added._
- Never commit secrets (API keys, passwords). Use environment variables.
- Document every automation in its own README inside `automations/`.

## Open questions
- Confirm the audience assumption above.
- Which platforms are the videos for?
