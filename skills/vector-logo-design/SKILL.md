---
name: vector-logo-design
description: Design and deliver genuine scalable logo systems as SVG/PDF with path-based geometry, font-independent marks, small-size QA, transparent previews, and production-ready packaging. Use for icons, emblems, mascots, monograms, and logos containing non-Latin glyphs.
---

# Vector Logo Design

## Outcome

Produce a logo that is **actually vector**, visually distinctive, technically portable, and legible at its smallest intended size. The deliverable is not complete until the SVG parses, renders, survives icon-size QA, and ships with editable/vector files.

## Default deliverable

Unless the user specifies otherwise, create:

- editable transparent-background SVG master with named component groups
- expanded interchange SVG when the master uses `<use>`, masks, or importer-sensitive appearances
- vector PDF export
- transparent 2048 px PNG
- transparent 256 px icon PNG
- light-background presentation preview
- ZIP containing sources, exports, and a concise README

Use a normalized square `viewBox` such as `0 0 1024 1024` for standalone marks. Preserve generous safe area.

## Workflow

### 1. Reduce the brief to one visual idea

Identify:

- subject or symbol
- defining silhouette
- palette
- required lettering/glyphs
- intended scale and placement

Do not add a wordmark, gradients, shadows, multiple variants, or decorative detail unless it serves the brief. Prefer one memorable construction over a family of weak options.

### 2. Build real vector geometry

Use SVG paths and primitive shapes. Avoid:

- embedded raster images
- traced AI-image noise
- clipping stacks that are hard to edit
- accidental internal outlines from overlapping stroked circles
- filter effects that break portability

For cloud/wool/organic bodies, prefer one continuous filled silhouette with one exterior stroke rather than many individually stroked circles.

### 3. Treat typography and symbols as geometry

First lock the **exact visible sequence and count** before drawing. `メーメ`, two separate `メ` eyes, and Latin `meh-meh` are different briefs. Do not infer or restore punctuation/long-vowel marks after the user removes them.

Choose one of two explicit construction modes:

#### Mode A — font-derived typographic fidelity

Use when the user wants an established type style:

1. Choose a typeface whose license permits the intended use.
2. Convert required glyphs to vector outlines.
3. Embed paths rather than live `<text>`.
4. Record the glyph source/license when commercial licensing matters.

Use `scripts/glyphs_to_svg_paths.py` for properly licensed TTF/OTF/TTC/OTC sources.

#### Mode B — original hand-drawn glyph geometry

Use when the user rejects premade fonts or asks for custom lettering:

1. Draw the character directly with Bézier paths or vector strokes; do **not** convert or trace a font glyph.
2. Preserve the character's asymmetric stroke logic. A simplified `メ` easily collapses into a generic `X` if both diagonals have equal length, weight, and angle.
3. Make the primary sweep longer and curved, and the secondary crossing stroke shorter and directionally distinct.
4. Render at 2048 px and 256 px; revise if a reader sees an `X`, decorative slash, or punctuation that was not requested.
5. Verify the SVG contains no `<text>` or font references when the brief requires fully original path lettering.
6. When the user asks for rounded terminals, use genuine vector `stroke-linecap="round"` and `stroke-linejoin="round"` (or equivalent outlined round ends). Keep the long and short strokes asymmetric so rounding does not turn the character into an `X` or chevron. Inspect an enlarged close-up and the true 256 px mark.
7. Distinguish **outer rounded tips** from an **inner crossing junction**. If the short secondary stroke should merge into the long primary sweep, terminate its centerline on the primary stroke centerline. Do not continue it past the crossing: a round cap beyond the intersection creates a visible bulb/nub even when both paths are otherwise smooth. Inspect the junction at high magnification, not only the complete logo.
8. For cross-application handoff, preserve the editable stroked master and also offer an expanded/outlined interchange SVG if stroke rendering may vary between editors.

See `references/sheep-meeme-case.md` for the corrected mascot-lettering workflow, `templates/custom-me-eyes.svg` for the base font-free construction, `templates/rounded-tip-custom-me-eyes.svg` for round-cap terminals, and `templates/rounded-tip-clean-junction-me-eyes.svg` for a no-nub merged junction.

### 4. Design for contrast and background behavior

- Keep the editable master transparent unless a background is part of the mark.
- Verify black features on light backgrounds and white features on dark backgrounds.
- If the transparent preview looks misleading in a dark UI, provide a separate light-background presentation preview—do not bake that preview background into the master.
- Ensure the silhouette remains recognizable before inspecting interior detail.

### 5. QA at multiple scales

Render and inspect at minimum:

- 2048 px: path smoothness, balance, alignment, accidental tangencies
- 256 px: icon recognition and symbol/glyph readability
- optionally 64 px: favicon/app-tab survival

Required questions:

- Does the subject read instantly from silhouette alone?
- Are required characters genuinely legible rather than merely suggestive?
- Do narrow gaps close up?
- Do strokes disappear or merge?
- Is the face/expression balanced?
- Are visual weights and margins symmetric where intended?

If a semantic element fails at 256 px, fix the vector and re-render. Do not claim the full-size view is enough.

### 5A. Treat pose language as a silhouette constraint

For mascot marks, wording such as `side view`, `looking back`, or `head turned over the shoulder` must be visible from the outer construction—not merely asserted in the description.

For a side-view body with a backward head turn:

- establish body direction with tail, belly, leg placement, and shoulder mass
- shift or tuck the head inward over the shoulder rather than leaving it in a normal forward head position
- use overlap/occlusion and head rotation to show the turn
- test the mark as a black silhouette before relying on facial detail

A front-facing face attached at the body's ordinary front can read as a normal frontal mascot, not an over-shoulder turn.

### 5B. Option sets must contain real alternatives

When the user asks for multiple options, vary the underlying construction—not just stroke width or tiny rotations. Useful axes include silhouette proportion, head placement, geometric versus organic language, body compactness, and degree of shoulder turn. Build a numbered contact sheet, then inspect every option at actual icon size. Reject or repair any option that violates a hard lock such as `no mouth`, `no dash`, or an exact glyph count.

### 5C. Build fluff through occlusion, not just roundness

When a mascot brief says the wool should be `more fluffy`, `cover the head almost`, or have ears `coming out from the wool`, do not merely make the body rounder. Express fluff as **layering and occlusion**:

1. Draw short legs behind the body.
2. Draw the main continuous wool body.
3. Place ears and black face above the body.
4. Overlay a foreground wool hood/ring that hides most of the face perimeter.
5. Draw only the required eye marks inside the remaining opening.

A compound `fill-rule="evenodd"` path is useful for the wool hood: one scalloped outer contour plus one smaller face-opening contour. It creates a clean fluffy ring with one editable object and outlines both the wool edge and face opening. Keep ears behind this ring but extend them beyond its outer contour so they visibly emerge from the wool.

For short-leg requests, shorten the actual visible leg projection rather than only moving the body downward. Stub legs should support the silhouette without becoming the dominant vertical mass.

For hand-drawn eye glyphs on a rotated head:

- prefer bespoke filled, tapered Bézier sweeps over two equal-width crossing strokes
- separate the two glyphs enough to survive 256 px
- counter-rotate the glyph group when head rotation makes the characters read as chevrons or punctuation
- preserve head gesture and glyph orientation independently

### 5D. A simplification reset overrides accumulated complexity

When the user says a direction is no longer needed and replaces it with something like `just one big body with the head tucked inside`, treat that as a **structural reset**, not another constraint to append. Drop stale requirements such as side-view anatomy, five-option exploration, separate wool hoods, shoulder-turn staging, tails, or multiple layered masses unless the user explicitly retains them.

For a single-body tucked-head mascot:

1. Build one oversized continuous wool silhouette with one exterior outline.
2. Put only tiny legs behind that silhouette.
3. Place a small black face well inside the body boundary.
4. Let ears barely emerge from the surrounding wool.
5. Use minimal same-color foreground wool overlaps to hide the face crown/sides; avoid a separately outlined hood/ring if it makes the sheep look assembled from multiple bodies.
6. Keep all required eye glyph geometry fully inside the black opening. If white glyphs spill onto white wool, they visually disappear and become punctuation; shrink and center them, then re-render at 256 px.
7. Deliver one resolved mark when the user explicitly rejects option exploration.

Use `templates/single-body-tucked-head.svg` as a font-free starting construction.

### 5E. Freeze an accepted design before micro-variation

When the user says `lock the current design`, stop changing the silhouette. Treat the accepted SVG as a canonical artifact, not a visual suggestion.

1. Copy the accepted SVG to an explicitly named locked master before generating variants.
2. State the only editable variable, such as `eye glyph definition`, `color`, or `wordmark spacing`.
3. Isolate that variable in one named SVG element such as `<g id="meEye">`.
4. Generate variants by replacing only that element. Avoid incidental formatting, path, viewBox, color, or placement changes elsewhere.
5. Record both the full master SHA-256 and a checksum of the SVG after stripping the allowed variable.
6. Independently verify every variant against that non-variable checksum before delivery.

Use `scripts/verify_svg_variant_lock.py` for symbol-only explorations. A useful eye-refinement sheet shows the complete locked mark, an enlarged eye detail, and a true-256-px row. This makes the comparison about the requested variable rather than inviting another body redesign.

Do not claim a design is locked merely because it looks similar. Back the claim with a preserved master and a machine-verifiable geometry checksum.

### 5F. Make production editability explicit

`Vector` and `pleasant to edit later` are different quality levels. A technically valid SVG can still be an anonymous path soup or rely on `<use>` instances that import inconsistently across design applications.

For production handoff:

- organize major components into stable named groups such as `SILHOUETTE`, `HEAD`, `EARS`, `LEGS`, `OVERLAPS`, `SYMBOLS`, and `WORDMARK`
- keep one clean working master with reusable symbols when linked editing is useful
- also provide an expanded interchange SVG when `<use>`, masks, compound appearances, or strokes may import unpredictably; duplicate instances as ordinary paths rather than rasterizing
- preserve the transparent SVG as source of truth; treat PDF as print/handoff and PNG as preview only
- document palette values, `viewBox`, stroke behavior, symbol construction, and which file should be edited
- avoid flattening everything into one compound path unless the user explicitly needs a single-cut/engraving silhouette

When asked how editable a file is, be candid: identify which parts are separate paths, which are linked instances, whether layers are named, and what needs expanding/detaching in Illustrator, Figma, Affinity Designer, or Inkscape. If the master is technically editable but poorly organized, improve the handoff instead of overselling it.

See `references/editable-vector-handoff.md` for the application-specific checklist.

### 5G. Apply numeric component revisions without breaking accepted locks

When the user accepts a mark and then requests a precise change such as `increase the head by 15%`, do not redraw or eyeball path coordinates. Treat the named component as an assembly and transform it deterministically.

1. Define the exact scope of the component. For a tucked mascot head, this normally includes the face, ears, foreground wool overlaps, and eye art so the occlusion relationship scales coherently. Keep the body and legs outside that group when they remain locked.
2. Wrap the assembly in a stable named group such as `HEAD_UNIT_115`.
3. Scale around an explicit visual center:

```svg
<g id="HEAD_UNIT_115"
   transform="translate(512 460) scale(1.15) translate(-512 -460)">
  <!-- face, ears, overlaps, eye art -->
</g>
```

4. Record the scale, center, changed stroke widths, and unchanged groups in the delivery manifest.
5. Compare against the prior mark in a before/after sheet and at true icon size. A mathematically correct scale can still create tangencies, crowd the body outline, or weaken the tucked/embedded reading.

Be explicit about compounded stroke weight: a stroke inside a scaled group grows visually with the group unless `vector-effect="non-scaling-stroke"` is used. The displayed result is approximately `local stroke width × group scale`. If the user asks for both a larger component and thicker strokes, choose the local width with this multiplication in mind so the result does not overshoot.

After thickening intersecting custom strokes, re-check corrected junctions at high magnification. A clean centerline termination should remain buried inside the primary sweep; added weight must not recreate a previously removed cap/nub.

Do not reuse a whole-document checksum after intentionally regrouping/scaling one component: the serialized SVG has legitimately changed. Instead, compare canonicalized geometry for the specifically locked groups/elements and separately assert the requested group transform and local stroke values. Use `scripts/verify_svg_component_revision.py` for ID-based component checks.

### 5H. Choose restrained type or a custom wordmark deliberately

When a mascot brand gains a name, do not automatically attach a stock rounded font—or imitate the mascot in every letter—and call it a logo. Decide first whether the brand needs quiet typographic authority or expressive custom lettering.

By default, the first wordmark direction should be **simple Scandinavian restraint**: clean lowercase neo-grotesk/humanist sans, regular-to-medium weight, open counters, restrained tracking, and no decorative wool arches or bubbly monoline gimmicks. Mascot-derived custom lettering is opt-in, not the default. If the client rejects a wordmark as poor text and asks for something simple, perform a full typographic reset rather than polishing the same decorative construction.

Treat either direction as a small repeatable type system:

1. Lock the exact visible sequence, case, spacing, and punctuation before drawing (`mehmeh`, `meh meh`, and `meh-meh` are different identities).
2. Reuse a small set of geometric rules across letters: stroke weight, terminal shape, arch radius, counter openness, ascender height, and baseline.
3. Give repeated letters identical underlying geometry unless an intentional alternate adds real value. Name groups by letter and occurrence (`LETTER_M_1`, `LETTER_M_2`) so the master remains easy to edit.
4. Introduce brand-specific motifs only when the user explicitly wants custom display lettering. For a soft mascot, wool-like `m` arches, open `e` bowls, and ear-like `h` ascenders can create affinity—but they can also make a wordmark feel childish or over-designed. In a Scandinavian direction, remove those motifs and let proportion, spacing, and weight carry the identity.
5. For a restrained font-derived wordmark, choose a commercially suitable/licensed typeface, tune variable axes and tracking first, then convert the exact approved glyph sequence to permanent outlines. Record family, designer, version, weight, optical size, tracking, and license; do not call a font-derived outline `custom lettering`.
6. Test the standalone wordmark at its real small-width use case, not only at 2048 px. A short lowercase name should still separate and read in order around 256 px wide.
7. Test a horizontal mascot lockup separately. The wordmark must remain the readable brand name; the mascot should not dwarf it or become an unrelated icon floating beside it.
8. If a custom working master uses editable rounded strokes, also provide a filled-path interchange SVG. Generate it from the Bézier centerlines and actual stroke width—never by tracing a rendered PNG. Preserve the stroked master because it is usually easier to revise. A font-derived wordmark converted directly to glyph outlines already satisfies the outlined-master requirement.
9. Measure expanded-master fidelity by rendering both versions to the same dimensions and comparing edge differences. Small antialiasing differences are acceptable; visible changes to counters, terminals, spacing, or letter rhythm are not.
10. Package the standalone wordmark and the approved lockup as separate primary assets. Do not force the mascot into every application.
11. Treat punctuation-bearing mascot micro-marks as an **optical composition**, not merely normal typesetting shrunk down. A baseline period between eye glyphs can read as a nose, while an oversized/heavy sequence can look pasted onto the face. Compare the literal sequence at full size and true icon size; test one weight lighter, about 10% smaller, and optically center punctuation when that preserves the requested reading. Keep the public wordmark typography unchanged unless the user also rejects it.
12. A later request to “save the previous version” is a **selection/reversion signal**, not permission to blend experiments. Restore the exact earlier eye geometry from its preserved master, keep later Latin/punctuation tests archived separately, and modify only the newly named attribute. For “`メメ` eyes, no rounded edge,” scope `no rounded edge` to the eye group unless the user also names the fluffy body: use `stroke-linecap="butt"` and `stroke-linejoin="miter"`, retain two glyphs with no dash, then inspect enlarged terminals and the true 256 px icon. Do not square the mascot’s outer wool silhouette by accident.
13. When the user supplies photographed signage or another brand as a typography reference, extract transferable attributes—slant, connectivity, stroke contrast, loops, opening-capital scale, baseline, and formality—rather than tracing its glyphs. Internally compare a small licensed shortlist on the exact brand string, select one resolved direction, and document any case distinction such as brand `mehmeh` versus visible `Mehmeh`. For connected scripts, apply OpenType shaping (`kern`, `liga`, `calt`) with HarfBuzz before converting FontTools glyphs to outlines; a naïve cmap loop can break joins and spacing. Keep an accepted mascot frozen while changing only the wordmark, then QA the standalone script near 256 px wide and the full lockup near 512 px wide.

See `references/custom-wordmark-and-lockup.md` for a worked mascot-wordmark construction, geometric stroke expansion, QA, and handoff pattern. See `references/mehmeh-scandinavian-mm-eyes.md` for the typographic-reset pattern after decorative lettering is rejected, geometry-locked Latin eye experiments, and clean reversion to the preferred square-cut katakana eye variant. See `references/reference-inspired-script-wordmarks.md` for the style-abstraction, HarfBuzz shaping, case-lock, and signature-lockup workflow.

### 5I. Save decision state for cross-agent continuation

When the user may hand the identity project to another agent, do not send only the latest production ZIP. Build a self-contained handoff that preserves the **decision state**:

- current preferred masters directly accessible, plus the complete production package
- original references with a note separating transferable qualities from literal copying
- only meaningful rejected/superseded variants, clearly labeled with why they lost
- exact locked components and exact variables the next agent may change
- canonical brand spelling versus any visible case stylization
- small-size QA requirements, license/source provenance, recursive file hashes, and archive integrity results
- a ready-to-paste continuation brief that tells the next agent what to inspect first

Preserve originals and collect by copying. Integrity-test nested archives before the outer archive. A handoff is incomplete if the next agent can see the files but cannot tell which geometry is approved, which direction is superseded, or what must remain untouched.

When auditing a received handoff rather than creating one:

- recompute manifest sizes/hashes and verify direct current masters match nested-package copies
- inspect scripts before running them; a claimed rebuild source must use archive-relative paths and include every required intermediate asset
- detect duplicate SVG IDs after combining child SVGs—XML validity and successful rendering do not prove DOM/accessibility correctness
- do not leave an older lockup inside `CURRENT_PREFERRED` without an explicit `legacy` or `superseded` label
- separate technical acceptance (integrity, vector purity, portability, reproducibility) from visual acceptance (legibility, balance, and small-size survival)

See `references/cross-agent-logo-handoff.md` for the folder structure, manifest checklist, lock-scope examples, and the mehmeh worked pattern. See `references/handoff-archive-audit.md` for a reusable received-ZIP audit covering safe extraction, nested integrity, duplicate IDs, vector/PDF checks, transparent-preview pitfalls, and build reproducibility.

### 6. Validate technically

Typical checks:

```bash
xmllint --noout logo.svg
rsvg-convert -w 2048 -h 2048 -o logo_2048.png logo.svg
rsvg-convert -w 256 -h 256 -o logo_256.png logo.svg
rsvg-convert -f pdf -o logo_vector.pdf logo.svg
magick identify logo_2048.png logo_256.png
file logo_vector.pdf
```

Confirm transparent PNGs report an alpha channel. Open/render the SVG rather than relying only on XML validity.

### 7. Package and verify

Include:

- master SVG
- vector PDF
- transparent PNG exports
- presentation preview
- README with palette, viewBox, background behavior, font/glyph status, and usage notes

Integrity-check the archive:

```bash
unzip -t LOGO_PACKAGE.zip
sha256sum LOGO_PACKAGE.zip
```

## Common failure modes

### It is called vector but contains raster content

Reject. Rebuild with paths/primitives or explicitly label the result as a raster concept.

### Glyphs look right only at large size

Increase scale/weight, reduce surrounding detail, or simplify using authentic character structure. Never replace a real glyph with an ambiguous X-like mark just to make it bolder.

### White logo disappears in preview

The master may be correct but the viewer background is wrong. Supply a light neutral preview while keeping the master transparent.

### Live text changes on another machine

Convert to paths. Do not depend on the viewer having the source font.

### Logo is visually busy

Remove detail before polishing. Preserve the one defining idea and the required semantic symbols.

## User-specific quality bar

By default, deliver genuine SVG/PDF vector assets rather than only a raster preview. Symbols and typography should be outlined when portability matters, verified at icon scale, and packaged with editable source plus a clean preview.

Treat explicit removals and representation choices as hard locks across every option: if the client says `no nose`, `no mouth`, `no dash`, or `do not use a premade font`, do not restore those elements for friendliness, linguistic completeness, or legibility. Solve legibility inside the requested construction method. When the client asks for five options, send a numbered comparison sheet plus individual PNGs and a package containing all SVG/PDF masters.
