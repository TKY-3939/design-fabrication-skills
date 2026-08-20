# Scandinavian Wordmark + Literal `M.M` Mascot Eyes

## Trigger

Use this pattern when a mascot brand needs a restrained wordmark and later replaces expressive eye glyphs with an exact Latin sequence.

## Typographic reset after rejection

If the user rejects custom lettering as poor text and asks for something simple/Scandinavian, do not keep polishing the decorative concept. Reset the typography:

- lowercase neo-grotesk or humanist sans
- regular-to-medium public wordmark weight
- open counters and restrained tracking
- no mascot-derived wool arches or bubbly monoline gimmicks

Worked direction: Inter Display Medium, `wght=500`, `opsz=32`, tracking about `0.022em`, converted directly to glyph outlines. Record designer/version/license. Call it **font-derived outlined typography**, not custom lettering.

## Literal symbol replacement

For a request such as “make the eyes `M.M`”:

1. Lock the exact sequence and case: uppercase `M`, period, uppercase `M`.
2. Separate the public wordmark decision from the mascot micro-mark decision. Tiny face detail may need a different weight or optical treatment, but do not assume “bolder is better”; excess weight can make the glyphs look pasted onto the face.
3. Convert all three glyphs to paths and assign explicit IDs such as `MM_1_M`, `MM_2_DOT`, and `MM_3_M`.
4. Put them in one named symbol group and replace only the old eye-art group/use. Do not redraw the mascot.
5. Account for any parent scale: a 115% head group also enlarges the inserted eye art.
6. Inspect the period deliberately. At a normal baseline it can read as a nose. Because the characters are now geometry, it is valid to raise the period to the optical center when the exact visible sequence still reads as `M.M`.
7. If the first pass feels label-like or crowded, make a controlled before/after refinement rather than redrawing: reduce the group around 10%, move one weight lighter, and adjust only punctuation position. Re-check the true 256 px mark before accepting it.

### Worked final correction

The first mehmeh test used Inter Display Bold `wght=700`, target box `150 × 56`, with a normal baseline period. It was legible but visually heavy; the low dot could behave like a nose.

The stronger final candidate preserved the public wordmark at Inter Display Medium 500 and changed only the face micro-mark:

- Inter Display SemiBold `wght=600`, `opsz=32`
- target box reduced to `135 × 50.4`—exactly 90% of the first target
- period raised `620` font units before the outer Y-flip/scale, placing it optically between the two M glyphs
- exact outlined sequence and IDs retained
- body, legs, head, ears, wool overlaps, 115% head transform, and lowercase wordmark verified unchanged

This correction improved breathing room and made the dot a separator rather than a nose while remaining legible in the 256 px mascot and 512 px lockup.

## Final selection: clean reversion to square-cut `メメ`

The Latin `M.M` studies were useful comparisons, but the user ultimately selected the preserved earlier katakana-eye concept and added one precise correction: **no rounded eye edges**. Treat this as a clean reversion, not a hybrid:

1. Start from the exact pre-`M.M` accepted master with the 115% head and two custom `メ` symbols.
2. Keep body, legs, face, ears, wool overlaps, head transform, eye placement, and 18-unit eye stroke width unchanged.
3. Change only the eye symbol group from `stroke-linecap="round"` / `stroke-linejoin="round"` to `stroke-linecap="butt"` / `stroke-linejoin="miter"`.
4. Preserve exactly two `メ` eyes, with no center dash and no Latin `M.M` remnants.
5. Scope “no rounded edge” to the named eyes. The sheep’s outer wool contour remains rounded/fluffy unless the user explicitly asks to square the body outline.
6. Compare rounded versus square terminals in an enlarged face crop and verify the square-cut result at 256 px and in the 512 px lockup.
7. Archive the `M.M` variants separately; do not overwrite them or silently mix their typography into the selected katakana master.

This final selection is a useful reminder that an exploratory refinement can be technically successful yet still lose to an earlier, more distinctive symbol. Preserve reversible masters throughout logo iteration.

## Lock verification

Compare canonicalized geometry for all non-eye elements before delivery:

- root-level body and leg paths
- head, ear, and wool-overlap paths
- head-unit transform

Assert the exact eye path IDs separately. Do not rely on whole-file SHA equality because titles, definitions, and uses legitimately change.

## QA

Render and inspect:

- enlarged face crop: no clipping, wool collision, or remnants of old symbols
- true 256 px mascot: both `M` glyphs and period survive
- 512 px horizontal lockup: mascot detail remains recognizable and wordmark stays dominant/readable

Package standalone mascot and wordmark separately plus the approved lockup, SVG/PDF/PNG exports, font license, manifest, and source script.
