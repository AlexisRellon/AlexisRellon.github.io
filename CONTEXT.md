# Routing
| Task | Go to |
|---|---|
| First-time setup | setup/questionnaire.md |
| Gather facts, projects, certs | stages/01-research |
| Write copy (bio, case studies) | stages/02-content |
| Layout, visual system | stages/03-design |
| Implement / rebuild site | stages/04-build |
| QA, a11y, perf, SEO | stages/05-review |
| Add a blog post | shared/blog/_template.md, then stages/04-build/references/portfolio.src.html |
Flow: 01 → 02 → 03 → 04 → 05. Each stage reads the previous `output/`.
Final deliverable: `index.html` (root) = copy of `stages/04-build/output/portfolio.html`.
