# Build constraints
- Output is ONE self-contained HTML file (plain HTML/CSS/JS, no external requests, assets inlined as WebP). A small Python build script (Pillow) in stages/04-build/references/build/ assembles it.
- Sections: about, projects, experience, certifications, blog, contact.
- Sources: docs/resumes/Master Resume - Alexis John L. Rellon (v1).pdf; LinkedIn certifications; legacy site at D:\PersonalProjects\Personal Porfolio-deprecated.
- 3-in-1 extension trick: handled by owner; ignore.
- Exclude character references and phone numbers from all output.
- Blog: markdown posts per `shared/blog/_template.md`; built-in md parser; posts embedded as inline `<script type="text/markdown" class="post-src">`.
- Graduation: Aug 2026 (graduated), past tense. Contact: `mailto:alexisrellon.dev@gmail.com` only.
- Do not install design skills that fail the skills.sh audit (design-taste-frontend was blocked).
