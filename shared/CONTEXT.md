# shared/ — cross-stage assets
Inlined into the single HTML by `stages/04-build/references/build/build.py` (converted to WebP base64).
| Path | Contents | Used by |
|---|---|---|
| Logo.png, Logo-white.png | Brand logo (black / white) | Sidebar, favicon |
| portrait.png | Original portrait | Archived variants |
| web/ | Project screenshots (agaila, asip, aecreatives, myccs), `portrait-mono.webp` | Hero, project cards/previews |
| icons/ | Logos: aecr, agaila, asip, noah, lpu, myccs | Project cards, Experience |
| certs/ | Certificate images (Sololearn x4, SAP) | Certification previews |
| creative/ | `originals/` (renamed full-size), `web/` (900px WebP), `creative.json` (titles, categories) | Creative work gallery |
| blog/_template.md | Blog post template | Blog parser |
| creative/ | `originals/` (renamed full-size works), `web/` (900px WebP), `creative.json` (title, category, note). Regenerate with `stages/04-build/references/build/creative.py` | Creative work section |
| _source/ | Large originals (lpuform.*). Not built; safe to delete | — |
Creative work: edit the ITEMS list in `stages/04-build/references/build/creative.py` and re-run it (needs Pillow) to regenerate `creative/web` + `creative.json`; then rebuild.
MyCCS logo/screenshot were copied from D:\PersonalProjects\MyCCS (assets/icon.png, docs/app_screenshot/01-home-feed.png; sample data).
Rules: no character references or phone numbers.
