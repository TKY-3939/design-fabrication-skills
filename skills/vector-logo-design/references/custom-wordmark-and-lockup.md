# Mascot Wordmark + Lockup Reference

Use this reference when a finished mascot gains a brand name and needs a companion wordmark. It covers both original custom lettering and restrained font-derived outlines; choose the direction from the brand brief rather than assuming mascot-shaped type is always better.

## Worked construction: `examplebrand`

The useful lesson is the system, not the specific brand:

- Lock the exact sequence before drawing: `m e h m e h`.
- Use one consistent monoline weight with round caps and joins.
- Construct repeated letters from the same geometry and keep each occurrence in a named group.
- Relate lettering to the mascot through restrained motifs:
  - `m`: two soft arches suggesting wool
  - `e`: open bowl/counter for friendliness and small-size survival
  - `h`: taller rounded ascender suggesting an ear
- Do not turn every letter into a mascot feature; one or two correspondences are enough.

A practical wide-wordmark canvas is `viewBox="0 0 1450 360"`. For this proportion, a local stroke width around `46` produced a bold but readable six-letter mark. Treat these numbers as a starting ratio, not a universal preset.

## Scandinavian reset after decorative lettering is rejected

The first `examplebrand` companion wordmark was technically sound—original vector strokes, repeated named letter groups, round terminals, 256 px survival, and a verified mascot lockup—but the user rejected the text itself as not good enough and requested something `simple Scandinavian`.

The problem was not path quality. The wool-like `m` arches, highly rounded `e`, and ear-like `h` made the wordmark too bubbly and too eager to imitate the mascot. Continuing to polish those motifs would have automated the wrong direction. The correction was a full typographic reset:

- lowercase neutral neo-grotesk rather than custom mascot-shaped letters
- regular-to-medium weight rather than heavy rounded display weight
- open counters and unforced rhythm
- restrained positive tracking
- no ligature, separator, hyphen, or extra icon detail

A successful concrete implementation used **Inter Variable**, designed by Swedish designer Rasmus Andersson, under SIL Open Font License 1.1:

- exact text: `examplebrand`
- variation instance: `wght=500`, `opsz=32`
- tracking: `45` units on a `2048` UPM (`0.02197265625em`)
- output: one outlined SVG path per glyph occurrence with stable IDs
- tests: standalone renders at 2048, 512, and 256 px wide; horizontal mascot lockup at 2400 and 512 px wide

Inter is an example, not a mandatory universal choice. The durable selection criteria are Scandinavian restraint, readable lowercase rhythm, appropriate licensing, and good pairing with the accepted mark.

### Outline workflow for a variable font

1. Download from the typeface's authoritative repository and preserve the license file.
2. Verify family, version, and variation axes from the font metadata.
3. Instantiate the chosen `wght`/`opsz` values before extracting glyph geometry.
4. Tune tracking in font units before final scaling.
5. Use `fontTools.pens.svgPathPen.SVGPathPen` to emit permanent glyph outlines.
6. Keep each glyph occurrence named (`LETTER_1_M`, `LETTER_2_E`, etc.) even when repeated letters share the same source shape.
7. Verify production SVGs contain no `<text>`, `font-family`, `font-size`, or embedded `<image>`.
8. Package the outlined SVG/PDF/PNG assets with family, designer, version, axes, tracking, and license metadata.

Be precise in delivery language: this is an **outlined wordmark based on Inter**, not original custom lettering. Font independence in the final SVG does not erase the typeface's authorship or licensing provenance.

## Named master structure

```svg
<g id="WORDMARK"
   fill="none"
   stroke="#050505"
   stroke-width="46"
   stroke-linecap="round"
   stroke-linejoin="round">
  <g id="LETTER_M_1">…</g>
  <g id="LETTER_E_1">…</g>
  <g id="LETTER_H_1">…</g>
  <g id="LETTER_M_2">…</g>
  <g id="LETTER_E_2">…</g>
  <g id="LETTER_H_2">…</g>
</g>
```

Keep this stroked SVG as the easiest editing master.

## True stroke-to-path fallback without raster tracing

When a desktop stroke-expansion utility is unavailable, create an interchange SVG geometrically:

1. Parse each Bézier centerline.
2. Sample each segment densely enough that chord error is visually negligible.
3. Convert samples to a line geometry.
4. Buffer by `stroke_width / 2` using round cap and round join behavior.
5. Union overlapping paths within each letter.
6. Emit polygon exteriors/interiors as SVG filled paths with `fill-rule="evenodd"`.
7. Preserve each letter as a named group in the expanded file.

Python libraries such as `svgpathtools` plus `shapely` can implement this. This is geometric expansion of source Béziers—not tracing a PNG.

## Fidelity check

Render the stroked and expanded SVGs at identical dimensions, then compare them:

```bash
rsvg-convert -w 2048 -h 508 -o working.png working.svg
rsvg-convert -w 2048 -h 508 -o expanded.png expanded.svg
magick compare -metric AE working.png expanded.png difference.png
```

Interpret the number together with the difference image. Antialiasing edge variance is normal; changed counters, terminals, spacing, or joins are not.

## Horizontal lockup

Keep mascot and wordmark as separately named vector assemblies. A good first proportion is:

- mascot height: roughly 85–95% of lockup height
- wordmark cap/body height: roughly 45–55% of lockup height
- clear gap: at least one meaningful internal mascot feature width

Center the wordmark optically against the mascot mass, not merely against the SVG canvas. Test the lockup at 512 px wide: the mascot should remain recognizable and every brand-name letter should remain distinct.

## Delivery set

- editable stroked wordmark SVG
- expanded filled-path wordmark SVG
- vector PDF
- transparent full-size and 256 px wordmark PNGs
- separate horizontal lockup SVG/PDF/PNGs
- light-background previews
- README and manifest stating exact spelling, palette, edit master, font status, and hashes

Reject the handoff if any production SVG contains live `<text>`, a font dependency, or an embedded raster image when the design is claimed to be custom vector lettering.
