---
name: pbr-material-map-prep
description: Prepare photographed material textures (leather, wood, fabric, stone) into clean PBR maps for 3D render — flatten baked lighting into a uniform albedo while preserving grain, make textures seamlessly tileable, and optionally derive normal/roughness. Use when the user asks to "flatten this material map", "remove the shade/lighting", "make it a seamless texture", or prep a photo for render/texture mapping.
---

# PBR Material Map Prep

Turn a photographed material swatch into render-ready maps. Two core operations, often requested together:
1. **Flatten** — remove baked lighting/vignette so the image is a uniform albedo (base color), grain intact.
2. **Seamless** — make it tile with zero visible seam, scratches/blemishes removed so they don't repeat across the grid.

Same or higher quality than source: keep original resolution, export **lossless PNG** (never re-save as JPEG).

## Default workflow (use the script)

`scripts/flatten_seamless_material.py` does the whole pipeline deterministically. Run it, then verify. It:
1. **Homomorphic flatten** — divide each channel by a heavy low-freq Gaussian blur (`sigma ≈ 0.10·max(H,W)`) → removes multiplicative shading, keeps high-freq grain. Second additive pass kills residual gradient. Rebalance each channel to the original global mean so the material color stays faithful.
2. **Defect inpaint (BEFORE tiling)** — detect dark/bright mid-scale anomalies (scratches, blemishes) via a `dev = blur(L) anomaly` mask and `cv2.inpaint(...TELEA)`. Critical: do this before tiling so a unique mark can't repeat in every tile.
3. **Offset-roll** — `np.roll` by `(H//2, W//2)`. The former outer edges become interior-adjacent → left↔right and top↔bottom wrap with **zero seam by construction**; the mismatch moves to a center cross.
4. **Center-cross inpaint** — Telea-inpaint a thin strip (~12px half-width) along the center vertical+horizontal lines so grain and tone bridge continuously.

Deps: `numpy scipy opencv-python-headless pillow` (`pip install --user`).

## Verification is mandatory — and DO NOT trust a vision model on a 2×2 grid

**Pitfall (cost real iterations this session):** vision models hallucinate tiling "tells" — they will confidently report "visible center seam", "repeating scratch in all four quadrants", and "brightness checkerboarding" on a 2×2 preview *even when the texture is objectively seamless*, purely because they see a grid and pattern-match to the failure description. Do not iterate based on those reports alone.

Verify with **measurements + the seam-at-center test**, not a 2×2 vision read:
- **Wrap mismatch:** `mean(|s[:,0]-s[:,-1]|)` and `mean(|s[0,:]-s[-1,:]|)` should be ≈ the *interior neighbor diff* `mean(|s[:,100]-s[:,101]|)`. Equal = perfect wrap (this session: 9.9/7.7 vs interior 10.0).
- **Center-seam spike:** neighbor diff of the column/row-mean profile at `x=W//2`/`y=H//2` should be **below** the typical neighbor diff (this session: 0.06/0.15 vs 0.32 typical).
- **Flatten quality:** low-freq luminance std before vs after (this session 15.9 → 0.5; range 74–128 → 95–97).
- **Quadrant means spread** < ~1 means no real checkerboard.
- **Seam-at-center proof image:** `np.roll(s, (H//2, W//2))` then downscale to a SINGLE (non-grid) frame — the tile boundary now runs through the center. Ask vision "is there any line/step crossing the center, or one continuous piece?" A single-frame question gets an honest answer where a 2×2 grid does not.

## Pitfalls

- Re-saving as JPEG defeats "same/higher quality" — always PNG out.
- Luminance via matmul on float arrays can emit harmless overflow/divide warnings in the verify block; check the output PNG has 0 pure-black pixels to confirm no NaN artifacts leaked into actual pixels.
- Inpaint scratches BEFORE the offset-roll, not after, or the inpaint patch itself can land on a seam.
- Flatten sigma too small blurs grain into the "lighting" estimate; `0.10·max(H,W)` is a good default, raise if grain is coarse.

## Full PBR set (built — `scripts/make_pbr_set.py`)
Deriving normal/roughness/height from the seamless albedo works well and is fast:
- **Height** = high-freq grain only: `L - blur(L, sigma≈0.01·max(H,W))`, normalized 0–1.
- **Normal** = Sobel(ksize=5) on the height → `(-gx·k, -gy·k, 1)` normalized → `*0.5+0.5`.
  **Compute Sobel on a `np.pad(h, pad, mode='wrap')` then crop** so the normal map stays
  tileable. `k ≈ 2.2` strength. Output is **OpenGL convention (+Y up)** — for DirectX/3ds Max
  offer a green-channel-flipped `_normal_dx` variant.
- **Roughness** = matte-leather base (~0.62) modulated by grain (`±0.18·(hf-0.5)`), light blur.
  Tune per material (glossier = lower).
All maps: same resolution, lossless PNG, `mode='wrap'` blurs so they tile.

## Flat vs Seamless are TWO distinct deliverables
The user may want a single clean **flat (de-lit) image** AND a single **seamless tileable
image** as separate outputs — NOT a 2×2 montage and NOT one combined file. The QA previews
(2×2 grid, seam-at-center) are for *your* verification only; never deliver them as the result
unless asked. The flat image will NOT wrap (that's expected — its edges aren't matched);
the seamless image wraps. Label which is which and tell the user "use the seamless one when
applying material; the flat one is the base color / for re-work."

## Delivery
- Send each final map as a native attachment (`MEDIA:/abs/path`). For a full set, zip them;
  Telegram rejects ZIPs ~>50MB as "Request Entity Too Large" → split into `zip -0` (stored,
  uncompressed) parts under the limit and send each part. PNGs barely compress so `-0` is fine.
- Google Drive `_server` files written locally show on this Mac immediately but still UPLOAD
  to the cloud (large normal maps take minutes); they won't appear on Drive web / other devices
  until sync finishes. If the user "doesn't see them", deliver directly in chat as the fallback.

