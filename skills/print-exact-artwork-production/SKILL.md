---
name: print-exact-artwork-production
description: >
  Produce or mark up print-ready artwork where REAL-WORLD physical dimensions must be
  exact — game playmats/boards with true card slots, print templates, cut/fold guides,
  A-series or inch-sized posters, and tiled copyright watermarks over technical drawings.
  Covers mm-first geometry authoring, assert-based fit checks, verifying printed size from
  the FILE (not the code), generated-background + programmatic-overlay split, PyMuPDF
  watermarking on rotated pages, and the mandatory vision-QA loop. Use when the user asks
  for something at a named physical size ("A3", "24x14 in", "63x88 mm cards"), says
  "correct proportions / make sure the size is right", or wants a watermark tiled across a PDF.
metadata:
  hermes:
    tags: [print, geometry, pdf, playmat, watermark, pillow, pymupdf]
    related_skills: [gpt-image-2-hana-workflow, tesla-custom-wraps, nano-pdf]
---

# Print-Exact Artwork Production

For any deliverable where a ruler could prove you wrong. The whole discipline is:
**author in real units, verify from the output file, and QA with eyes.**

---

## 1. Author geometry in MILLIMETRES, convert exactly once

Never lay out in pixels and back-solve the physical size — that is how a "63 mm" slot ends
up 61.4 mm. Define one conversion and express every dimension in mm.

```python
DPI = 300
PX  = DPI / 25.4                    # px per mm
mm  = lambda v: v * PX

A3_W, A3_H   = 420.0, 297.0         # A3 landscape
CW_MM, CH_MM = 63.0, 88.0           # e.g. official One Piece / standard TCG card
CW, CH = round(CW_MM * PX), round(CH_MM * PX)     # 744 x 1039 px
W,  H  = round(A3_W * PX), round(A3_H * PX)       # 4961 x 3508 px
```

Then every draw call takes mm and converts at the boundary (`slot(x_mm, y_mm, ...)`).
Rounding to whole px costs ~0.03 mm — irrelevant in print, and it keeps edges crisp.

**Useful real sizes:** TCG card 63 × 88 mm · A3 420 × 297 · A4 297 × 210 · A2 594 × 420 ·
standard playmat 24 × 14 in. Print bleed, when asked for, is +3 mm per edge.

## 2. Assert the layout fits — let the geometry fail loudly

Put `assert` on every span BEFORE rendering. This is not defensive noise; in practice it is
what catches an impossible request early instead of shipping a squashed mat.

```python
GAP = (avail - n * CW_MM) / (n - 1)
assert GAP >= 1.5,  f"gap too small: {GAP}"          # fired at -9.0 mm -> caught real conflict
assert TRASH_X + CH_MM <= A3_W - MARGIN, "trash overflow"
assert BOTTOM <= A3_H - 6, f"height overflow {BOTTOM}"
```

## 3. When it genuinely doesn't fit: keep TRUE SIZE, compact the ARRANGEMENT, and say so

The most important judgement call in this class of task. Scaling the cards to make a layout
fit destroys the entire point of the deliverable, but silently doing it looks like success.

Worked example: the full official One Piece field (rotated Life column + 5 Character slots +
separate Deck column) needs **466 mm** of width. A3 is 420 mm. Resolution:

- **Kept** every slot at exactly 63 × 88 mm.
- **Changed** the arrangement — Life cards upright instead of rotated, Deck/Trash folded into
  the existing 5-column field, cost area drawn as a fan of 10 overlapping rested cards
  (which is how they physically sit anyway).
- **Told the user the trade-off in one line, with the number** (466 vs 420 mm) so they could
  overrule it (e.g. move to A2) rather than discovering the compromise later.

Never quietly shrink a specified physical dimension. State the conflict, show the arithmetic,
present the compromise you chose.

## 4. Split the work: generated background plate, programmatic precision layer

Image models cannot place a 63.00 mm rectangle, and they hallucinate text. So:

| Layer | Tool | Rule |
|---|---|---|
| Background art | GPT Image 2 / Nano Banana | **Explicitly forbid** text, letters, rectangles, card outlines, grids, UI, borders in both the prompt constraints and `negative_prompt`. Ask for a **low-contrast, uncluttered centre** so overlays stay readable. Match the aspect ratio to the target page (A3 ≈ 1.414 : 1). |
| Zones, labels, guides | Pillow `ImageDraw` | All geometry + all typography. Never let the generator draw these. |

Then blend the plate down before compositing so the overlay reads cleanly:
`bg = Image.blend(bg, Image.new("RGB", size, (250,244,230)), 0.16)`.
See `gpt-image-2-hana-workflow` for the raw Codex Responses call; background-plate prompt
specifics for this class are in `references/one-piece-tcg-playmat-a3.md`.

## 5. Verify the printed size from the OUTPUT FILE, not from your code

Your constants can be right while the saved file is wrong (missing `dpi=`, resampled export).
Prove it after saving:

```python
im = Image.open(png); w, h = im.size; dpi = im.info["dpi"][0]
print("%.2f x %.2f mm" % (w/dpi*25.4, h/dpi*25.4))     # -> 420.03 x 297.01
r = fitz.open(pdf)[0].rect                              # PDF is authoritative for print
print("%.1f x %.1f mm" % (r.width/72*25.4, r.height/72*25.4))   # -> 420.0 x 297.0
```

Always save `mat.save(png, dpi=(DPI, DPI))` **and** a PDF (`mat.save(pdf, "PDF",
resolution=DPI)`) — the PDF carries a real page box, so it is the file to send to a print shop.
Stamp the mat itself with `PRINT AT 100% — DO NOT SCALE TO FIT`; "Fit to Page" silently breaks
every dimension you just guaranteed.

## 6. Mandatory vision QA loop — it finds what the code cannot

Render a downscaled preview (`resize((W//4, H//4))`) and inspect it with `vision_analyze`
every iteration, asking pointed questions ("is anything off-canvas? any text collisions?
any leftover artifact?"). In this session that loop caught **three real bugs the asserts and
printed numbers all missed**: a rotated slot running off the right edge, footer text
colliding with the phase strip, and a ghost box from a bad erase. Reviewers judge these by
eye — self-check before asking him to look.

## Pitfalls

- **You cannot "erase" on an RGBA overlay by drawing a transparent rectangle.** Alpha
  compositing with `fill=(0,0,0,0)` is a no-op, so the earlier shape stays → ghost box.
  There is no undo: compute the correct position first and draw each element exactly once.
  If you find yourself drawing then covering, restructure the layout code instead.
- **Rotated cards change which dimension is which.** A "rested" DON!!/mana card occupies
  88 × 63, not 63 × 88. Right-align it with `x = PAGE_W - MARGIN - CH_MM` (long edge), or it
  overflows — placing it on a column grid sized for upright cards pushed it 9 mm off-page.
- **`insert_text(rotate=)` only accepts 0/90/180/270.** For an arbitrary angle use
  `morph=(pivot, fitz.Matrix(deg))` — see §7.
- **Don't recall physical specs from memory.** Card and page dimensions are cheap to verify
  and expensive to get wrong. Fetch the authoritative source (§8).
- **Low-res previews exaggerate angles and hide thin strokes.** Confirm a suspicious angle
  with a large single-sample test render before "fixing" geometry that was already correct.

---

## 7. PyMuPDF: tiled watermark across a PDF, including rotated pages

For "add copyright across the whole PDF, small, repeated". The trap is `/Rotate` pages
(technical drawings are commonly `rotation=270`): naive `insert_text` lands sideways or
mirrored. Compensate with the page's derotation matrix **and** pass `rotate=page.rotation`.

```python
import fitz
doc  = fitz.open(src)
text = "© 2026 YOUR STUDIO — ALL RIGHTS RESERVED"
for page in doc:
    W, H  = page.rect.width, page.rect.height      # visual space
    derot = page.derotation_matrix
    rot   = page.rotation                          # e.g. 270
    row, y = 0, 40
    while y < H + 120:
        x = 30 if row % 2 == 0 else 30 - 300/2     # offset alternate rows
        while x < W + 120:
            pt = fitz.Point(x, y) * derot          # visual -> unrotated page coords
            page.insert_text(
                pt, text, fontsize=6.5, fontname="helv",
                color=(0.72, 0.72, 0.72), rotate=rot,
                fill_opacity=0.55, overlay=True,
                morph=(pt, fitz.Matrix(45)),       # 45° diagonal; omit for horizontal
            )
            x += 300
        y += 110
        row += 1
doc.save(out, garbage=3, deflate=True)
```

Defaults that read as professional rather than defacing: **6.5 pt, grey `0.72`, 55 % opacity,
~300 × 110 px tile, alternate rows offset by half a step.** Run the tiles over photos/renders
too, not just whitespace, so the mark cannot be cropped off. Verify by rasterising
(`page.get_pixmap(dpi=60)`) and checking with vision that the text is horizontal/legible and
the linework underneath still reads.

`fitz.Matrix(45)` renders text rising left-to-right (`/`). If unsure of the sign, render one
oversized sample glyph line and look at it rather than guessing.

### 7b. Single large diagonal stamp ("CONFIDENTIAL DOCUMENT") — must be an OVERLAY

Different job from the tiled mark: one corner-to-corner phrase at ~30 % opacity across a
drawing sheet. Two traps, both hit on a rotated (`/Rotate 270`) A3 drawing in 2026-08:

- **`overlay=False` puts the stamp UNDER the artwork and an opaque image eats it.** The first
  pass drew as an underlay; the sheet's product render swallowed the final third and the word
  "DOCUMENT" vanished. A confidentiality mark that disappears over the one image people
  screenshot is worthless. Use `overlay=True`. Same reasoning applies to any legal/ownership
  mark — under a photo it is decoration, not notice.
- **Work in mediabox space, then restore rotation.** Set `page.set_rotation(0)`, place the
  text against `page.rect`, and set the original rotation back afterwards. Otherwise the
  phrase reads sideways on the rotated sheet.

```python
rot = page.rotation
page.set_rotation(0)                                  # author in mediabox space
r     = page.rect
angle = -math.degrees(math.atan2(r.height, r.width))  # ascend left->right along the diagonal
diag  = math.hypot(r.width, r.height)
fs = 100
while fitz.get_text_length(TEXT, fontname="hebo", fontsize=fs) > diag * 0.78 and fs > 10:
    fs -= 1                                           # shrink to ~78% of the diagonal
tw = fitz.get_text_length(TEXT, fontname="hebo", fontsize=fs)
c  = fitz.Point(r.width / 2, r.height / 2)
page.insert_text(fitz.Point(c.x - tw / 2, c.y + fs * 0.35), TEXT,
                 fontsize=fs, fontname="hebo", color=(0.35, 0.35, 0.35),
                 fill_opacity=0.30, morph=(c, fitz.Matrix(angle)), overlay=True)
page.set_rotation(rot)                                # restore
```

Sizing to ~78 % of the diagonal leaves margin so the phrase never clips a corner. Vision-QA
that the full phrase is readable **over the darkest image on the page**, and that dimensions
and title-block text underneath remain legible.

**Say the honest thing about protection.** A text-layer stamp is a visual deterrent, not
security — any PDF editor removes it, and vector geometry underneath stays measurable and
reusable. When drawings go to a factory or supplier for quotation, the real safeguards are the
NDA and a flattened raster export. Offer the flattened version rather than implying the
watermark protects the file.

## 8. Get the spec from the authoritative source

Expect to verify against the official spec — one usually exists. Layout
and dimensions came from **Bandai's official rule manual PDF** (`/pdf/rule_manual.pdf`, the
"Areas" page), found by navigating the official site and grepping anchors for `.pdf`:

```javascript
Array.from(document.querySelectorAll('a')).map(a => a.href).filter(h => /pdf/i.test(h))
```

Then extract and read the diagram page with PyMuPDF + `vision_analyze`. Official rulebook
PDFs are the best source for game-field layouts — better than blog playmat images. If the
usual research tools are unavailable, go to the source site with the browser instead of
falling back on recall.

## Deliverable checklist

- [ ] Every physical dimension authored in mm; one `PX` conversion.
- [ ] Asserts pass for width, height, and every gap.
- [ ] Card/element size preserved at true size; any arrangement compromise stated with numbers.
- [ ] Printed size verified by re-opening the PNG (dpi) and the PDF (page box in mm).
- [ ] Both PNG (with `dpi=`) and PDF exported; PDF offered as the print-shop file.
- [ ] `PRINT AT 100% — DO NOT SCALE TO FIT` on the artwork.
- [ ] Vision QA passed: nothing off-canvas, no text collisions, no ghost artifacts.
- [ ] Background art contains no generated text, boxes, or grids.

## References

- `references/one-piece-tcg-playmat-a3.md` — full worked build: official field layout, the
  466-vs-420 mm A3 conflict and its resolution, background-plate prompt, verified numbers.
