# Sheep `メ`-Eyes Mascot Logo Case

## Brief evolution

The mark began as a white-wool sheep with a black face and `メーメ` integrated into the eyes. The user then tightened the brief:

- remove every nose/mouth mark
- do not use a premade font or converted font outline
- draw the `メ` forms as original vector geometry
- show the body in side view with the head turned back over the shoulder
- remove the center `ー`, leaving exactly two `メ` eye symbols
- produce five genuinely different options
- make the sheep substantially fluffier so wool wraps around and obscures most of the head
- make the ears visibly emerge from behind/through the wool
- shorten the legs into unobtrusive stubs
- improve the bespoke `メ` artwork rather than falling back to a premade or converted font

These changes are hard constraints, not stylistic suggestions.

## What failed

### Symmetric improvised strokes

The first handmade `メ` marks used two near-equal crossing strokes. At icon size they read as `X-X`. The issue was semantic: a required character became another symbol.

### Premade glyph outlines

Converting authentic font glyphs to paths improved legibility, but it still violated the later request for an original, non-font construction. Path conversion removes a runtime font dependency; it does **not** make the lettering original.

### Normal head placement described as a turn

A frontal face placed at the body's ordinary front edge can still read as a normal mascot head. An over-shoulder turn needs visible structural cues from head placement, rotation, shoulder overlap, tail/body direction, and occlusion.

### Restoring the long-vowel mark

`メーメ` contains `ー`, but the user explicitly removed the center mark. Do not restore it for linguistic completeness. The visual brief became exactly two `メ` eyes.

## Correct custom `メ` construction

Use two deliberately asymmetric vector strokes:

1. a shorter secondary diagonal
2. a longer curved primary sweep running from upper-right toward lower-left

Example starter geometry:

```svg
<g stroke="#FFFFFF" stroke-width="13"
   stroke-linecap="round" stroke-linejoin="round">
  <path d="M10 25C25 32 43 45 63 66"/>
  <path d="M67 5C61 32 49 57 31 76C22 86 12 95 1 102"/>
</g>
```

Do not mirror the two strokes into a balanced X. Adjust control points by eye and test with Japanese readers or strict visual QA. Repeat the construction for the second eye; add no center path when the brief says no dash.

A reusable starter is available at `templates/custom-me-eyes.svg`.

## Refined fluffy head-wrap solution

The useful correction was not simply “add more cloud bumps.” The face needed to look physically swallowed by wool while preserving a readable black opening.

Use this layer order:

1. short black legs
2. continuous white side-view body
3. black ears and black face
4. white foreground wool hood/ring
5. two custom `メ` eye marks

Build the hood as a compound even-odd path:

- an irregular scalloped outer contour creates the fluffy mass
- a narrow inner contour cuts out the visible black face opening
- the inner opening should expose only the central face, not the face perimeter
- ears sit behind the hood and extend beyond it, creating the “coming out from the wool” cue

This technique is cleaner than stacking many separately stroked white circles, which creates unwanted internal seams.

The later eye refinement used **filled tapered Bézier sweeps** rather than equal-weight stroked diagonals. Filled sweeps allow a short secondary stroke and a longer curved primary stroke to keep distinct visual roles. On a strongly rotated head, counter-rotate only the eye-art group; otherwise the two `メ` marks can collapse into chevrons even when the head pose itself is correct.

For this compact mascot, short legs should appear as small rounded stubs beneath the body. Long rectangular legs weaken the fluffy mass and make the animal feel tall rather than plush.

## Side-view / head-turn construction

A reliable sequence:

1. Draw the body silhouette first and make direction obvious with tail, belly, and legs.
2. Create a shoulder mass at the front of the body.
3. Shift the head inward over that shoulder and rotate it toward the viewer.
4. Let the head overlap the wool to communicate depth and turning.
5. Test the logo with all interior eye details hidden. If the turn disappears, fix the silhouette rather than adding explanation.

## Five-option workflow

For a requested option set, vary class-level geometry:

- classic balanced turn
- compact/cloud-like silhouette
- elongated editorial silhouette
- geometric/angular construction
- tucked-back head with strongest shoulder-turn cue

Build a numbered contact sheet and a separate true-256-px sheet. Every option must preserve the same hard locks.

## Final simplification reset: one body, embedded head

The user ultimately rejected the side-view option set and separate fluffy head-wrap construction: `no need, just a one big body with head tug inside`.

This was not a minor visual adjustment. It superseded the earlier side-view, shoulder-turn, five-option, tail, and separate hood/ring requirements. The successful response reduced the mascot to:

1. one oversized continuous white wool silhouette
2. two tiny black leg stubs behind it
3. one small black face inset well inside the body
4. ear tips emerging from the body wool
5. minimal white wool overlaps hiding the face crown and sides
6. exactly two custom `メ` marks, with no other facial detail

The first embedded-head render placed the two white `メ` marks too widely. Their outer strokes crossed onto white wool and disappeared at 256 px, making the marks read like fragments. The correction was to shrink and center both marks entirely within the black face opening. This is a semantic contrast check, not merely alignment polish.

General lesson: when a user simplifies the governing silhouette, remove the now-unwanted design system instead of trying to preserve all earlier work. One continuous mass can be more faithful than a technically sophisticated compound wool ring.

Reusable construction: `templates/single-body-tucked-head.svg`.

## Locking the accepted body for eye-only refinement

After the single-body mark was accepted, the next request was to lock the current design and refine only the eyes. The correct response was not another mascot option set.

The accepted SVG was frozen as a canonical master. The two visible eye instances referenced one replaceable `<g id="meEye">` definition. Five eye styles were generated by changing only that definition:

- soft calligraphic sweep
- clearer traditional katakana structure
- rounded monoline treatment
- editorial tapered treatment
- icon-weight bold treatment

The body, head, wool overlaps, ears, legs, palette, `viewBox`, proportions, and eye placement stayed unchanged. This was verified by removing the `meEye` definition and its `<use>` instances from every file, hashing the remainder, and requiring all variants to match the locked master checksum.

For micro-typography comparison, the useful contact sheet contained three views per option:

1. the complete locked logo
2. an enlarged face/eye detail
3. the complete mark rendered at true 256 px

This prevents a request to refine one feature from silently becoming another silhouette redesign. It also makes `locked` a verifiable artifact property rather than a subjective claim.

The best general hierarchy was:

- a clear katakana construction for overall recognition
- a bolder construction for very small icons
- softer or editorial variants only when their lighter strokes still survive 256 px

Rounded equal-width crossing strokes remain the highest-risk option because they can drift toward an `X` even when technically built from original paths.

## Rounded-terminal refinement on a locked mark

The next correction was narrowly scoped: keep the accepted sheep locked, but make the ends of both `メ` symbols round instead of sharp/cut. This is an eye-variable change, not permission to alter the mascot.

The reliable construction used two original open Bézier strokes per `メ` with:

```svg
fill="none"
stroke="#FFFFFF"
stroke-width="15"
stroke-linecap="round"
stroke-linejoin="round"
```

Keep the secondary stroke shorter and the primary sweep longer/curved. Round caps soften the terminal ends, but equal-length symmetric strokes still collapse into an `X`; cap style does not replace authentic asymmetric character structure.

### Subsequent correction: remove the inner rounded nub

The first round-cap version let the short secondary stroke continue slightly beyond its intersection with the long sweep. Because that endpoint also had a round cap, it produced a small bulb/tail on the inner-lower-right side of each `メ`. The user annotated those exact protrusions and requested that they not come out.

The correct construction is not to flatten every cap. Preserve round caps on the **visible exterior tips**, but end the short stroke **on the centerline of the long stroke**. With equal stroke widths, centering the short-stroke endpoint inside the long stroke makes the two shapes union visually into one seamless junction; no capped tail remains visible beyond the sweep.

Example clean junction:

```svg
<g fill="none" stroke="#FFFFFF" stroke-width="15"
   stroke-linecap="round" stroke-linejoin="round">
  <!-- Ends on the primary sweep centerline; does not pass through -->
  <path d="M11 24C29 29 46 39 61 47"/>
  <path d="M78 6C73 31 61 52 42 69C31 79 19 87 7 94"/>
</g>
```

Important: `stroke-linejoin="round"` does not solve this when the two strokes are separate paths. The artifact comes from the secondary path's round **end cap** protruding past the primary path. Fix the endpoint geometry, then inspect the union at high magnification.

QA the result in three ways:

1. enlarged face close-up to verify every exterior terminal is genuinely round and the inner junction has no nub
2. full locked logo to confirm visual balance
3. true 256 px icon to confirm the two marks survive without becoming chevrons

Recompute the stripped non-eye geometry checksum after the edit and require it to match the frozen master. For production handoff, keep the round-cap stroke master because it is easiest to tune, and provide an expanded-outline interchange SVG when the destination editor or print workflow may interpret strokes differently.

Reusable constructions: `templates/rounded-tip-custom-me-eyes.svg` and `templates/rounded-tip-clean-junction-me-eyes.svg`.

## Exact head enlargement plus thicker eye strokes

After the clean-junction version was accepted, the user requested two deliberate changes: make the eyes thicker and increase the head by 15%. The correct scope was the complete tucked-head assembly—not the black face path alone:

- black face
- both ears
- foreground white wool overlaps that create the tucked effect
- both eye symbols

Scaling only the face would have broken the occlusion relationship and made the wool opening feel too small. Scaling the whole sheep would have violated the accepted oversized-body proportion. The body and tiny legs therefore remained outside the transformed group.

The exact revision used a named assembly and an explicit center:

```svg
<g id="HEAD_UNIT_115"
   transform="translate(512 460) scale(1.15) translate(-512 -460)">
  <!-- ears, face, wool overlaps, eye instances -->
</g>
```

The eye master remained inside `<defs>` and its local stroke width changed from `15` to `18`. Because the eye instances sit inside a group scaled by `1.15`, the displayed stroke weight is effectively `18 × 1.15 = 20.7` in the original coordinate system. This compounding must be considered whenever size and weight are requested together; otherwise a seemingly modest local change can become visually excessive.

The short eye stroke still ended on the primary sweep centerline. Thickening the strokes did not restore the annotated inner nub because both paths shared the same junction center. Nevertheless, the corrected junction was re-inspected at enlarged scale and at true 256 px.

### Scoped lock verification

A global stripped-SVG checksum was appropriate for eye-definition-only variants, but it was no longer the right proof once the head paths were intentionally regrouped and transformed. The XML structure legitimately changed.

The verification therefore became component-scoped:

1. Parse baseline and revision SVGs structurally rather than comparing formatting.
2. Compare canonical geometry/attributes for the locked body and leg elements.
3. Assert the revised head group has the exact `scale(1.15)` transform and declared center.
4. Assert the eye definition has the requested local stroke width.
5. Visually compare before/after at presentation size and true 256 px.

Future production SVGs should assign IDs to accepted groups (`BODY`, `LEGS`, `HEAD_UNIT`, `EYES`) before iterative refinement. This makes precise lock verification straightforward with `scripts/verify_svg_component_revision.py`.

## Editability lesson

The delivered SVG was technically editable because every visible component was vector geometry, but the user correctly asked how comfortable it would be to change later. Future production masters should not stop at technical editability:

- group and name body, legs, ears, head, wool overlaps, and eye symbols
- keep a linked-symbol working master for efficient repeated edits
- provide an expanded interchange SVG with independent eye paths for editors that import `<use>` inconsistently
- explain that SVG is the redesign source, PDF is print/handoff, and PNG is preview only
- disclose honestly when a file is editable but not yet layer-organized

See `references/editable-vector-handoff.md` and `scripts/verify_svg_variant_lock.py`.

## QA checklist

- [ ] White body and black face read immediately
- [ ] Body direction is visibly side-on
- [ ] Head visibly turns back over shoulder
- [ ] Exactly two custom `メ` marks
- [ ] No `ー`, hyphen, nose, mouth, or friendly muzzle mark
- [ ] No `<text>`, font family, or font-derived glyph outline when original lettering is required
- [ ] `メ` does not collapse into `X` at 256 px
- [ ] Rounded-tip versions have no short-stroke cap/nub protruding past the inner junction
- [ ] Tail, legs, ears, and face do not merge at icon size
- [ ] SVG parses and renders; PDF remains vector
- [ ] Individual options plus contact sheet and source package are delivered
