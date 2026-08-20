# One Piece TCG Playmat — A3 build (2026-07-24)

Session-specific detail for `print-exact-artwork-production`. Two deliverables were produced:
a 24 × 14 in desk mat first, then an A3 version at the user's request.

## Authoritative field layout

Source: **Bandai official rule manual**, `https://en.onepiece-cardgame.com/pdf/rule_manual.pdf`
(17 pages; the "Areas" diagram is **page index 6**, printed page 05). Found via the official
site → `beginners/how-to-play.php`, then grepping anchors for `.pdf`. Note `/rule/` and
`/howtoplay/` return 404 — the real paths are `/rules/`, `/beginners/`, `/play-guide/`.

Extracted text lists the eight areas verbatim:

1. **Character area** — where Character cards are placed (up to 5)
2. **Leader area** — single Leader card, face-up from the start
3. **Stage area** — max 1 card
4. **Deck**
5. **Trash** — K.O.'d Characters and activated Events
6. **Cost area** — DON!! cards from the DON!! deck (up to 10)
7. **DON!! deck**
8. **Life** — cards equal to the Leader's Life value, face-down

The manual also states: "The Leader area, Character area, Stage area, and cost area are
collectively referred to as *the field*."

Cards in the **Life** area and **rested DON!!** in the cost area sit **rotated 90°** — so they
occupy 88 × 63 mm, not 63 × 88.

## Card size

**63 × 88 mm** (standard TCG). At 300 dpi = **744 × 1039 px**, ratio 1.3965.

## The A3 conflict — 466 mm needed vs 420 mm available

Full official spread at 100 % card size, laid out side by side:

```
rotated Life column (88) + 5 Character slots (5 × 63 = 315) + Deck column (63) = 466 mm
A3 landscape width                                                              = 420 mm
                                                                       overflow =  46 mm
```

Vertically it was fine: `24 top + 88 + 6 + 88 + 6 + 63 = 275 mm` of 297.

**Resolution — kept true card size, compacted the arrangement:**

- Life cards **upright** in the left column (still exactly 63 × 88) instead of rotated,
  overlapping downward — saves 25 mm.
- **Deck and Trash folded into the same 5-column field** rather than a dedicated 6th column.
- **Cost area as a fan of 10 overlapping rested DON!!** (step 7.44 mm), which is how they
  physically stack anyway.
- Turn-phase strip moved from a vertical column to a horizontal strip along the bottom.

Final horizontal plan (mm): `MARGIN 6 | Life 63 | gap 4 | field 73..404 (5 × 63, gap 4) | margin 16`.
Vertical bands: Character `y=24`, Leader/Stage/Deck `y=118`, DON!!/Cost/Trash `y=212`,
phase strip `y=278.5..286.5`.

## Verified output numbers

```
A3 canvas : 4961 x 3508 px   (420.03 x 297.01 mm from PNG dpi metadata)
PDF page  : 1190.64 x 841.92 pt -> 420.0 x 297.0 mm   (exact A3)
card slot : 744 x 1039 px -> 62.99 x 87.97 mm, ratio 1.3965
DON step  : 7.44 mm
```

## Background plate prompt (GPT Image 2 via Codex)

`gpt-image-2`, `size=1536x1024`, `quality=high`, JSON prompt. Concept that worked well:

- Antique hand-drawn **sea chart of a fictional archipelago** — island silhouettes, dotted
  voyage routes, depth soundings, rhumb lines.
- Left edge: ornate gold **compass rose** + sea-monster cartouche. Right edge: faded
  tall-masted **caravel** in ink-and-wash. Top edge: narrow band of turquoise ocean.
- Centre deliberately **low-detail open parchment**, with a very faint straw-hat
  skull-and-crossbones embossed at ~8 % opacity.
- Palette: deep ocean teal/navy, aged parchment cream, weathered gold, muted crimson accent.

Critical constraint lines (both in `constraints` and `negative_prompt`) — without these the
model draws its own card boxes and gibberish text:

```
absolutely no lettering, no numerals, no words, no signatures, no watermark text of any kind
no rectangles, no card outlines, no zone boxes, no grid, no UI, no borders drawn on the artwork
keep the central region low-contrast and uncluttered so dark overlay graphics remain readable
single continuous illustration, no collage, no grid, no split screen, no panels
```

For the A3 version the same spec was reused with `composition` changed to
`"horizontal landscape plate, 1.414:1 A3 proportion, visual weight in the four corners"`.

Original artwork — no Toei/Bandai IP in the plate, so it is safe for personal print.

## Bugs the vision-QA loop caught

Three, none visible in the printed numbers or caught by asserts:

1. **TRASH ran off the right edge.** A rotated (88 mm wide) slot was placed on the upright
   63 mm column grid at x = 341 → 429 mm on a 420 mm page. Fix: right-align explicitly,
   `TRASH_X = A3_W - MARGIN - CH_MM`, plus an assert.
2. **Footer text collided with the phase strip** at the bottom. Fix: moved the footer note to
   the top-right.
3. **Ghost box behind DON!!** — an attempted "erase" by drawing `fill=(0,0,0,0)` over an
   already-drawn upright slot. Alpha compositing does not erase; the outline stayed. Fix:
   restructured so each slot is drawn once, correctly.

An earlier 24 × 14 in iteration also had the rotated **LIFE label render off-canvas** because
the rotated-text helper composited at the slot origin instead of centring on the column — the
`rot_text(txt, f, fill, cx, cy)` helper that centres on a point fixed it.

## Files produced

- `~/Desktop/onepiece-tcg-playmat-A3.png` / `.pdf` — A3, 300 dpi
- `~/Desktop/onepiece-tcg-playmat-24x14.png` — original desk-mat size
- Build script pattern: mm-first Pillow layout, `/tmp/build_a3.py`

## Possible follow-ups the user was offered

Two-player mirrored version (both sides of the table, needs A2), or a darker colourway.
