# Stage 4: Build
## Inputs
| Source | Location | Scope | Why |
|---|---|---|---|
| Design | ../03-design/output/ | Full | Spec |
| Copy + facts | ../02-content/output/, ../01-research/output/ | Full | Content |
| Source template | references/portfolio.src.html | Full | HTML/JS with {{PLACEHOLDERS}} |
| Theme CSS | references/build/theme.css | Full | Overrides appended at build |
| Fonts | references/fonts/ | Full | Sora 700, Inter 400 (embedded) |
| Assets | ../../shared/ (Logo*, icons/, certs/, web/) | Full | Inlined as WebP base64 |
## Process
1. Edit `references/portfolio.src.html` (content/JS) or `references/build/theme.css` (look).
2. Rebuild: `python stages/04-build/references/build/build.py <project-root>` (needs Pillow).
3. Copy `output/portfolio.html` to repo-root `index.html`.
4. Update the build log.
## Outputs
| Artifact | Location | Format |
|---|---|---|
| Site (single file) | output/portfolio.html | HTML, no external requests |
| Earlier theme variants | output/variants/ | HTML (archive) |
| Build log | output/portfolio-build.md | Markdown |
