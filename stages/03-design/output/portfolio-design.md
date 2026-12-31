# Design spec (draft v1)
Basis: brand.md, Figma hero (gradient blue wave, big bold heading, small serif body, black pill CTA with arrow).

## Sitemap (single page, anchored)
Hero → About → Projects → Resume → Blog → Contact → Footer. Sticky nav + theme toggle. Blog opens posts in an in-page view (hash route `#/blog/slug`).

## Tokens
| Token | Light | Dark |
|---|---|---|
| --bg | #ffffff | #0b1620 |
| --surface | #f3f7fb | #10222f |
| --text | #0b1620 | #eaf2f8 |
| --muted | #4a5b6a | #9db1c2 |
| --blue (primary) | #014f86 | #013a63 |
| --accent (links/focus on dark) | #014f86 | #5aa9e6 |
| --border | #dbe5ee | #1d3547 |
| CTA bg | #000 / white text | #fff / black text |
Logo: Logo.png (light), Logo-white.png (dark), swapped by theme.
Dark note: #013a63 is too dark for text on dark bg → use only for fills/gradients; --accent for text and focus rings.

## Type (no external deps)
- Heading: Sora 700 (embedded base64), fallback system-ui
- Body: Inter 400 (embedded base64), fallback system-ui
- Mono (labels, tags): `ui-monospace, Consolas, monospace`
- Scale: hero clamp(2.5rem, 8vw, 5.5rem) · h2 clamp(1.75rem, 4vw, 2.75rem) · body 1.0625rem/1.6

## Layout
- Max width 1100px, 8px grid, section padding clamp(4rem, 10vw, 8rem)
- Hero: gradient wave (--blue → bg, SVG), greeting "Hey, I'm Alexis", tagline, pill CTA
- Projects: featured cards grid (1/2/3 cols), compact list for the rest
- Resume: two-column timeline (experience | skills/certs), print-friendly
- Breakpoints: 640 / 1024

## Micro-interactions (CSS/JS, respect prefers-reduced-motion)
- Theme toggle: icon morph + 200ms color transition
- Scroll reveal (IntersectionObserver fade-up, staggered)
- CTA: arrow slides, pill expands on hover; magnetic effect optional
- Cards: lift + border glow; tag chips highlight
- Nav: active-section underline slide; scroll progress bar
- Cursor-follow gradient on hero (desktop only)
- Copy-email button with "Copied" toast
- Count-up for resume metrics (155, 1,964, 117, 50+)

## Accessibility / performance
- AA contrast, visible focus rings, skip link, semantic landmarks
- No external requests; images inlined as base64 (single file)

## Audit
- [x] Responsive plan
- [x] Contrast: --text on --bg ≥ 12:1; --muted ≥ 4.5:1 (verify in build)
- [x] Consistent tokens

## Final decisions (supersedes earlier tokens where different)
- Look: single-tone mono + Bayer dither on the page background only; rounded cards; Sora 700 / Inter 400.
- Layout: sticky grouped sidebar (Explore / Writing / Connect) + 720px column; numbered sections.
- Motion: name reveal, card deck (drag, tilt, auto-shuffle), notch → mini-browser (drop .55s, hold .3s, expand .7s), circle-reveal theme change, blur morph for Experience/Certifications toggles; all respect prefers-reduced-motion.
- Masks: portrait (rounded bottom + fade), carousel edge fade.
