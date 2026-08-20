"""
Flatten baked lighting + make a photographed material SEAMLESS, grain preserved, lossless PNG.

Usage:
    python3 flatten_seamless_material.py SRC.jpg OUT.png [--no-seamless]

Deps: pip install --user numpy scipy opencv-python-headless pillow

Pipeline:
1. Homomorphic flatten: divide each channel by a heavy low-freq blur -> removes
   vignette/shading, keeps grain. Rebalance to original mean color (faithful hue).
2. Inpaint defects (scratches/blemishes) on the FLAT image BEFORE tiling so no unique
   feature repeats across tiles.
3. Offset-roll by (H/2,W/2) -> outer edges tile by construction; mismatch -> center cross.
4. Inpaint a thin strip along the center cross (Telea) so grain & tone bridge continuously.
5. Verify: wrap mismatch vs interior, center-seam spike, flatten std; write a
   seam-at-center proof and a 2x2 preview (but TRUST THE MEASUREMENTS, not a 2x2 vision read).
"""
import sys
import numpy as np
import cv2
from PIL import Image
from scipy.ndimage import gaussian_filter

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    SRC, OUT = sys.argv[1], sys.argv[2]
    do_seamless = '--no-seamless' not in sys.argv

    img = Image.open(SRC).convert('RGB')
    a = np.asarray(img).astype(np.float32)
    H, W, _ = a.shape
    orig_mean = a.reshape(-1, 3).mean(0)

    # 1. flatten
    sigma = max(H, W) * 0.10
    flat = np.empty_like(a)
    for c in range(3):
        ch = a[:, :, c]
        low = np.maximum(gaussian_filter(ch, sigma=sigma, mode='reflect'), 1e-3)
        flat[:, :, c] = ch / low * low.mean()
    for c in range(3):
        ch = flat[:, :, c]
        low = gaussian_filter(ch, sigma=max(H, W) * 0.18, mode='reflect')
        flat[:, :, c] = ch - low + low.mean()
    fm = flat.reshape(-1, 3).mean(0)
    for c in range(3):
        flat[:, :, c] += orig_mean[c] - fm[c]
    flat = np.clip(flat, 0, 255)

    # 2. defect inpaint (dark + bright mid-scale anomalies)
    L = 0.299 * flat[:, :, 0] + 0.587 * flat[:, :, 1] + 0.114 * flat[:, :, 2]
    base = gaussian_filter(L, sigma=max(H, W) * 0.03, mode='reflect')
    dev = gaussian_filter(L - base, sigma=5, mode='reflect')
    sd = dev.std()
    defect = (dev < -3.0 * sd).astype(np.uint8) | (dev > 3.5 * sd).astype(np.uint8)
    defect = cv2.dilate(defect, np.ones((9, 9), np.uint8), iterations=1)
    flat_u = flat.astype(np.uint8)
    if defect.sum() > 0:
        flat_u = cv2.inpaint(flat_u, defect, 5, cv2.INPAINT_TELEA)
    print('defect px inpainted:', int(defect.sum()))

    if not do_seamless:
        Image.fromarray(flat_u).save(OUT)
        report(a, flat_u, H, W, seam=False)
        print('saved', OUT); return

    # 3. offset roll
    ox, oy = W // 2, H // 2
    rolled = np.roll(np.roll(flat_u, oy, axis=0), ox, axis=1)

    # 4. center-cross inpaint
    strip = 12
    seammask = np.zeros((H, W), np.uint8)
    seammask[:, ox - strip:ox + strip] = 1
    seammask[oy - strip:oy + strip, :] = 1
    seamless = cv2.inpaint(rolled, seammask, 7, cv2.INPAINT_TELEA)
    Image.fromarray(seamless).save(OUT)
    report(a, seamless, H, W, seam=True)

    # proofs
    s = seamless
    rolledproof = np.roll(np.roll(s, H // 2, 0), W // 2, 1)
    Image.fromarray(rolledproof).resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(
        OUT.rsplit('.', 1)[0] + '_seamcheck_rolled.png')
    half = Image.fromarray(s).resize((W // 2, H // 2), Image.Resampling.LANCZOS)
    tile = Image.new('RGB', (W, H))
    for i in range(2):
        for j in range(2):
            tile.paste(half, (j * (W // 2), i * (H // 2)))
    tile.save(OUT.rsplit('.', 1)[0] + '_tile2x2.png')
    print('saved', OUT)
    print('proofs: *_seamcheck_rolled.png (single-frame, trust this), *_tile2x2.png')


def report(src, out, H, W, seam):
    a = src.astype(np.float32); s = out.astype(np.float32)
    def uni(arr):
        Lf = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
        low = gaussian_filter(Lf, sigma=max(H, W) * 0.12, mode='reflect')
        return low.std(), low.min(), low.max()
    b = uni(a); f = uni(s)
    print(f"size {W}x{H}")
    print(f"low-freq lum std  before={b[0]:.2f}({b[1]:.0f}-{b[2]:.0f})  after={f[0]:.2f}({f[1]:.0f}-{f[2]:.0f})")
    print('pure-black px (should be 0):', int((s.sum(2) == 0).sum()))
    if seam:
        ox, oy = W // 2, H // 2
        lr = np.mean(np.abs(s[:, 0] - s[:, -1])); tb = np.mean(np.abs(s[0, :] - s[-1, :]))
        interior = np.mean(np.abs(s[:, 100] - s[:, 101]))
        Ls = 0.299 * s[:, :, 0] + 0.587 * s[:, :, 1] + 0.114 * s[:, :, 2]
        colm = Ls.mean(0); rowm = Ls.mean(1)
        vsp = abs(colm[ox] - colm[ox - 1]); hsp = abs(rowm[oy] - rowm[oy - 1])
        typ = np.median(np.abs(np.diff(colm)))
        q = [Ls[:oy, :ox].mean(), Ls[:oy, ox:].mean(), Ls[oy:, :ox].mean(), Ls[oy:, ox:].mean()]
        print(f"wrap mismatch L<->R={lr:.3f} T<->B={tb:.3f} (interior neighbor ~{interior:.3f}) -> equal = seamless")
        print(f"center seam spike vert={vsp:.3f} horiz={hsp:.3f} (typical neighbor ~{typ:.3f}) -> below typical = seamless")
        print(f"quadrant means spread={max(q)-min(q):.2f} (<~1 = no checkerboard)")


if __name__ == '__main__':
    main()
