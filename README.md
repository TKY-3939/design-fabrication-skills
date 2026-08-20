# Design & Fabrication Skills

Agent skills for work that has to survive contact with the physical world — print at exact millimetres, material maps that hold up under a render, vector logos that stay legible at 16px, and axonometric massing drawings that read as architecture.

Written and maintained by [Mililab](https://www.mililab.co), a design studio in Tokyo working across interiors and furniture.

Every skill here comes from shipped client work. Nothing is theoretical.

---

## Why these exist

Most agent skills describe *what* to do. These describe **how to verify you actually did it** — because in physical design the failure mode is silent. A playmat renders beautifully and prints 1.6mm too narrow. A normal map looks fine in the viewport and turns to plastic under a key light. A wordmark reads perfectly at 400px and dissolves in a favicon.

The shared discipline across all four:

1. **Author in real units** — millimetres, not pixels
2. **Assert before rendering** — let impossible geometry fail loudly
3. **Verify from the output file**, never from the code that made it
4. **Look at it** — a rendered visual QA pass, every time

---

## Skills

### `print-exact-artwork-production`

Print-ready artwork where a ruler could prove you wrong. Playmats with true card slots, cut and fold guides, A-series posters, tiled copyright watermarks over technical drawings.

Covers mm-first geometry authoring, assert-based fit checks, reading printed size back from the PDF, the generated-background + programmatic-overlay split, and PyMuPDF watermarking on rotated pages.

**Use when:** someone names a physical size — "A3", "24×14 in", "63×88 mm cards" — or asks for a watermark tiled across a PDF.

### `pbr-material-map-prep`

Turning a photographed material — leather, oak, boucle, stone — into a usable PBR set. Albedo delighting, normal generation, roughness derivation, seamless tiling without visible repeat.

**Use when:** you have a texture photograph and need it to behave correctly under arbitrary lighting.

### `vector-logo-design`

Genuine scalable logo systems as SVG and PDF, not raster previews. Custom wordmark construction, mascot-derived lettering, icon-scale legibility verification, and an editable-source handoff that a designer can actually open.

Includes verification scripts that lock variants and catch silent component drift between revisions.

**Use when:** the deliverable is a logo system rather than a single image.

### `architectural-massing-svg`

Programmatic axonometric building-massing and site diagrams in SVG. Scale control, context cropping, neighbour rings, topography, boundary and envelope rendering.

**Use when:** you need a site or massing drawing that reads as architecture, generated from coordinates rather than drawn by hand.

---

## Installation

These follow the standard agent-skill layout — a `SKILL.md` per skill, with optional `references/`, `scripts/`, and `templates/`.

```bash
git clone https://github.com/TKY-3939/design-fabrication-skills.git
cp -R design-fabrication-skills/skills/* ~/.claude/skills/
```

For Hermes / Claude Code, copy into your skills directory and they are discovered automatically. For other agent runtimes, point your skill loader at the `skills/` folder.

Each skill is self-contained. Take one, take all four.

---

## Structure

```
skills/
├── print-exact-artwork-production/
│   ├── SKILL.md
│   └── references/
├── pbr-material-map-prep/
│   ├── SKILL.md
│   └── scripts/
├── vector-logo-design/
│   ├── SKILL.md
│   ├── references/
│   ├── scripts/
│   └── templates/
└── architectural-massing-svg/
    └── SKILL.md
```

---

## Contributing

Corrections welcome, particularly from anyone who has hit a failure mode these skills do not yet cover. The bar is: it must have actually happened on real work.

## License

MIT — use them however you want.

---

<sub>Maintained by [Mililab](https://www.mililab.co) · Tokyo · design studio working across interiors and furniture</sub>
