# Review (final pass)
Method: static checks, headless-Chrome screenshots, Orca embedded browser (desktop 1280). Evidence in `screenshots/`.

## Verified
- [x] Inline JS parses (`node --check`); 0 console errors on load and across interactions.
- [x] No external requests; no PNG/JPEG data URIs left (all WebP).
- [x] Theme control, deck, previews (open/close/swap), experience + certifications toggles all exercised in Orca.
- [x] Scroll position preserved after preview closes.
- [x] Image attributes present (alt, draggable, loading, decoding, fetchpriority).
- [x] Head SEO present; title 50 chars, description 135 chars; JSON-LD Person.
- [x] No phone numbers or character references in output.

## Not verified
- [ ] Animation feel/timing (Orca renders ~2 fps); check in a normal browser.
- [ ] Mobile layout of the final file, light-mode contrast audit, keyboard-only pass.
- [ ] Lighthouse run; Google Rich Results test; live-iframe preview (sites may block framing).
- [ ] Other variants (not maintained).

## Audit follow-up (resolved)
- Headings: section titles are real `h2`, stack `h3`/`h4`, hidden "Focus areas" `h2`; no empty headings, no `role=heading` divs.
- Reduced motion: keeps 0.15s color/opacity feedback; animations and transforms off.
- Theme radiogroup: arrow/Home/End keys + roving tabindex. Mobile menu sets `main`/`footer` inert while open.
- Targets: 44px minimum on coarse pointers; type floor .75rem; all buttons typed; link names descriptive (aria-label contains visible text).
- Theming: `theme-color` follows the theme; caption colors tokenized (`--on-media`, `--shade`).
- Perf/SEO: gallery payload moved to end of file and recompressed (1.78 MB -> 1.45 MB); meta description 158 chars + `og:site_name`; `robots.txt` added.
- Still open (needs domain/content): canonical, `og:url`/`og:image`, sitemap, real blog posts, PNG/ICO + apple-touch-icon (conflicts with the all-WebP rule), carousel side cards clip on phones by design, unused legacy `--blue` tokens kept for the avatar fallback.
