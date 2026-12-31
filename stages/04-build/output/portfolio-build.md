# Build log (final)
Deliverable: `output/portfolio.html` (~484 KB, one file) → copied to root `index.html`.
Stack: plain HTML/CSS/JS; Sora 700 + Inter 400 embedded; all images WebP base64; no external requests.
Built from `references/portfolio.src.html` + `references/build/{build.py,theme.css}`.

## Features
- Layout: sticky grouped sidebar (SVG icons), command menu (Ctrl+K), numbered sections 01–05.
- Theme: system | light | dark segmented control, circle-reveal transition, dark default; mono + Bayer-dither background only.
- Hero: masked portrait (rounded bottom, soft fade), scramble/mask name reveal, stats, availability.
- Projects: 3-visible card deck (wrap-around, drag/hover tilt, auto-shuffle, edge fade mask); click opens notch → mini-browser preview (screenshot or live iframe), swap-while-closing.
- Experience: simple view ↔ full history (year groups, logos, details, skills) with blur morph.
- Certifications: simple cards ↔ all certifications (13, grouped, tilted); verify links; certificate image preview for Sololearn ×4 and SAP.
- Creative work (04): filterable masonry gallery of 22 works (Posters, Logos & branding, Digital art), first 6 shown + view all, click opens the notch preview (image fits fully). Data: shared/creative/.
- Mobile (<=900px): sticky top bar + full-screen overlay hamburger menu. Affiliations (VeloBuild), email icons, portrait favicon.
- Blog: built-in markdown parser, hash routes `#/blog/slug` (no posts yet).
- Contact: mailto only. SEO: title, description, robots, OG/Twitter, JSON-LD Person.
- Images: draggable=false, alt, loading, decoding, fetchpriority.

## Not done / known gaps
- No domain: canonical, sitemap, robots.txt, og:image pending.
- No blog posts; no resume download (owner handles the 3-in-1 file).
- TestWeave and JunkHop have no screenshots (initial tiles).
- Certificate images are viewer screenshots (right edge cropped). CAIP link opens East West validation page.
- Variants in `output/variants/` were built from the earlier template and are not maintained.

## Update (latest)
- Mobile/tablet (<=900px): sticky header + hamburger; menu is a full-height overlay panel (closes on link, Esc, outside tap).
- Favicon = portrait. Email icons in sidebar, hero, contact.
- Stack: simple view (12 chips + dashed "see more") <-> grouped full stack (8 groups incl. AI coding tools).
- New sections: 04 Creative work (22 items, filters, view all, notch preview), 05 Affiliations (VeloBuild). Projects now 7 (MyCCS with real logo + screenshot, LakadMap).
- File is now ~1.7 MB (creative gallery ~1.2 MB). Gotcha: `data-n` is used by the stats count-up; do not reuse it.
