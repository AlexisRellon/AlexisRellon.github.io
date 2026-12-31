# Personal Portfolio (ICM workspace)
Layer 0: where am I. Read `CONTEXT.md` next for routing.
- Stages in `stages/NN-name/` run in order; each has `CONTEXT.md` (contract), `references/` (stable), `output/` (per-run).
- `_config/` = brand/voice/design tokens (set once). `shared/` = cross-stage assets. `docs/resumes/` = source resumes.
- Config: `_config/brand.md`, `voice.md`, `constraints.md`.
- Only load files a stage's Inputs table lists. Never write outside the current stage's `output/`.
- Type `setup` to run `setup/questionnaire.md`.
- Final deliverable: root `index.html` (copy of `stages/04-build/output/portfolio.html`). Rebuild with `python stages/04-build/references/build/build.py <root>`.
- Archive: `stages/04-build/output/variants/` (old themes), `shared/_source/` (large source photos), `stages/05-review/output/screenshots/`.
