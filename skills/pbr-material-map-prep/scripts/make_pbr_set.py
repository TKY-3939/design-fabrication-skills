#!/usr/bin/env python3
"""Derive normal + roughness + height PBR maps from a SEAMLESS albedo PNG.
All maps stay tileable (wrap-mode blurs / wrap-padded Sobel) and are saved lossless.

Usage:
  python3 make_pbr_set.py <seamless_albedo.png> <out_dir> <BASENAME>
Produces:  <BASENAME>_albedo.png  _normal.png  _roughness.png  _height.png
Normal map = OpenGL (+Y up). For DirectX, flip the green channel.

Deps: numpy scipy opencv-python pillow  (pip install --user ...)
"""
import sys, os
import numpy as np
import cv2
from PIL import Image
from scipy.ndimage import gaussian_filter

def main():
    src = sys.argv[1]
    dest = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(src) or "."
    base = sys.argv[3] if len(sys.argv) > 3 else "material_2K"
    os.makedirs(dest, exist_ok=True)

    alb = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
    H, W, _ = alb.shape
    L = 0.299*alb[:,:,0] + 0.587*alb[:,:,1] + 0.114*alb[:,:,2]

    # height = high-freq grain (broad tone removed), normalized
    hf = L - gaussian_filter(L, sigma=max(H, W)*0.01, mode='wrap')
    hf = (hf - hf.min()) / (hf.max() - hf.min() + 1e-6)
    height = (hf*255).astype(np.uint8)

    # normal from height via wrap-padded Sobel (keeps tileable)
    strength = 2.2
    pad = 8
    hp = np.pad(hf.astype(np.float32), pad, mode='wrap')
    gx = cv2.Sobel(hp, cv2.CV_32F, 1, 0, ksize=5)[pad:-pad, pad:-pad]
    gy = cv2.Sobel(hp, cv2.CV_32F, 0, 1, ksize=5)[pad:-pad, pad:-pad]
    nx, ny, nz = -gx*strength, -gy*strength, np.ones_like(gx)
    norm = np.sqrt(nx*nx + ny*ny + nz*nz)
    nx, ny, nz = nx/norm, ny/norm, nz/norm
    normal = (np.stack([nx*0.5+0.5, ny*0.5+0.5, nz*0.5+0.5], -1)*255).astype(np.uint8)

    # roughness: matte base modulated by grain (tune base per material)
    rough = np.clip(0.62 + (hf-0.5)*0.18, 0, 1)
    rough = gaussian_filter(rough, sigma=1.0, mode='wrap')
    rough_u = (rough*255).astype(np.uint8)

    def save(name, arr, mode='RGB'):
        p = os.path.join(dest, name)
        Image.fromarray(arr, mode).save(p)
        print(f"{os.path.getsize(p):>9} bytes  {p}")

    save(f'{base}_albedo.png', np.asarray(Image.open(src).convert('RGB')))
    save(f'{base}_normal.png', normal)
    save(f'{base}_roughness.png', rough_u, 'L')
    save(f'{base}_height.png', height, 'L')
    print(f"size {W}x{H}  (normal = OpenGL +Y; flip green for DirectX)")

if __name__ == "__main__":
    main()
