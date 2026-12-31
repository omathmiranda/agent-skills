---
name: design_reference
description: Local searchable reference of styles, palettes, typography and UX guidelines so pages and documents avoid generic AI looks. Consult before building a new interface.
---

# Design reference

Database and search tool from ui-ux-pro-max-skill (MIT, license in `LICENSE-ui-ux-pro-max`), core only: `data/` CSVs and `scripts/search.py`, pure Python, no network. Tested in real use.

## How to use

```bash
python3 skills/design_reference/scripts/search.py "personal finance dashboard calm" --design-system --format markdown
python3 skills/design_reference/scripts/search.py "dark dashboard" --domain color
python3 skills/design_reference/scripts/search.py "readable serif body" --domain typography
python3 skills/design_reference/scripts/search.py "form validation" --domain ux
```

Domains: style, color, chart, landing, product, ux, typography, icons, gsap, react, web, google-fonts.

## Rules of use

- It is a reference, not automatic taste. One real test suggested a handwritten font for a finance dashboard: check every suggestion against context before applying. Incoherent suggestions get dropped without ceremony.
- The user's own taste governs: clean, direct panels over decoration. No glassmorphism, purple gradients or emoji-as-icons just because the database suggested them.
- Take mainly: palettes with checked contrast (4.5:1), readable type pairings, UX guidelines and delivery checklists (visible focus, reduced motion, touch targets).
- Do not use `--persist` or `--preview` unasked: no writing design-system files into the workspace on your own initiative.
- A Google Font only enters if the artifact already loads external fonts; prefer system fonts when they suffice.
