# Company profiles

| File | What |
|---|---|
| `Ismailco_Company_Profile.pdf` | Ismailco Medical Company (Jordan), 12 pages, red brand |
| `Ismailiya_Group_Company_Profile.pdf` | Ismailiya Medical Company (group), 12 pages, blue/green brand |
| `ismailco/index.html`, `ismailiya/index.html` | Editable sources (HTML + `base.css`) |
| `assets/` | Logos, photos (company website, old group profile), bioMérieux product photos |

Rebuild after editing: `node company/profiles/render.js` (both) or `node company/profiles/render.js ismailco`.
Add `--preview DIR` to also export one PNG per page.

## Facts to confirm before printing / sharing
- Ismailco: Eng. Alaa's title on the team page ("Operations Manager"); MMQC country. Confirmed Dec 2026: 80% market share, no customer names, MMQC = preventive-maintenance kits, Agena = MassARRAY.
- Ismailiya: Sudan company name; whether the old Iraq achievements, shareholdings and Baghdad address are still current;
  "#1 in laboratory supplies in Iraq" and "7+ countries". The old 2013 Iraq demographics and the USD 120M turnover were removed as outdated.
- Ismailco logo is upscaled from a small web image: replace `assets/ismailco/logo-ismailco.png` with the original logo file.
