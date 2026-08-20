# Editable Vector Handoff

## The three-file model

For marks intended to evolve, ship three distinct vector artifacts:

1. **Working master SVG** — named groups, reusable symbols, minimal duplication.
2. **Expanded interchange SVG** — symbol instances and fragile appearances converted to ordinary editable paths; no rasterization.
3. **Vector PDF** — print/vendor handoff, not the preferred redesign source.

PNGs are previews only.

## Recommended SVG organization

```text
LOGO
├── SILHOUETTE
├── LEGS
├── EARS
├── HEAD
├── OVERLAPS
├── SYMBOLS
│   ├── SYMBOL_LEFT
│   └── SYMBOL_RIGHT
└── WORDMARK (optional)
```

Use stable `id` values and, when useful, application layer labels. Keep palette and stroke widths centralized in a README or CSS variables. Avoid generic IDs such as `path1234` in the final master.

## Reusable symbols versus expanded paths

`<use href="#symbol">` is efficient and lets one source update every instance. It is ideal in the working master. Some applications import `<use>` as symbols/instances, while others detach, flatten, or alter it. Therefore:

- retain `<use>` in the working master when linked editing is desirable
- provide a second expanded SVG with each visible instance represented as ordinary paths
- never call the PNG an expanded version
- test-open the interchange file in at least one target editor when the application is known

## Application notes

### Adobe Illustrator

- Open the SVG rather than placing the PNG.
- Use the Layers panel and Direct Selection tool for component/node editing.
- Expand symbol instances or appearances only in a duplicate interchange file.
- Confirm strokes scale as intended when resizing.

### Figma

- Import or drag the SVG directly.
- Preserve groups; avoid Flatten unless a compound path is truly desired.
- Detach instances before independently editing repeated symbols.
- Recheck clipping, masks, and winding rules after import.

### Affinity Designer

- Open SVG directly and inspect the Layers panel.
- Convert instances/curves only in a duplicate.
- Confirm PDF export remains vector.

### Inkscape

- Open the SVG and use the Objects/Layers panel plus Node tool.
- Unlink clones when independent path editing is required.
- Save a separate plain/expanded SVG for interchange.

## Lock-first micro-variation

When a user accepts the mark but wants one element refined:

1. freeze an exact copy as `LOCKED_CURRENT_DESIGN.svg`
2. isolate the allowed variable in one named element, e.g. `<g id="meEye">`
3. generate variants by replacing only that block
4. calculate the SHA-256 of the full locked master
5. strip the allowed block and its instances, then checksum the remainder
6. require every variant to match that locked non-variable checksum
7. show full-logo, detail crop, and 256px comparisons

Use `scripts/verify_svg_variant_lock.py` for this check.

## README disclosure checklist

- [ ] Which file is the working master?
- [ ] Which file is expanded for interchange?
- [ ] Are any symbols, masks, clips, or live strokes present?
- [ ] Are visible words/glyphs live text, font outlines, or original paths?
- [ ] What are the palette values and `viewBox`?
- [ ] Do strokes scale with the mark?
- [ ] Which elements are intentionally locked?
- [ ] Are PNGs clearly labeled as previews only?
